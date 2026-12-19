#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Venue-layer preliminary checks for academic-paper-review skill.
Python standard library only.

Usage:
    python3 venue_checks.py <paper_dir_or_file> --profile ml-conference|biomed-journal [--out phase2_venue_results.md]

These are HEURISTIC preliminary checks. Agents must verify every item and
perform all semantic/visual checks; absence of a finding is not proof of compliance.
"""

import argparse
import os
import re
import sys
from dataclasses import dataclass
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    from static_checks import read_text, docx_text, strip_tex_comments, snippet
except Exception:  # pragma: no cover
    def read_text(p):
        with open(p, encoding="utf-8", errors="replace") as f:
            return f.read()

    def docx_text(p):
        return ""

    def strip_tex_comments(t):
        return re.sub(r"(?<!\\)%.*", "", t)

    def snippet(s, n=90):
        s = re.sub(r"\s+", " ", s.strip())
        return (s[: n - 1] + "…") if len(s) > n else s


@dataclass
class Finding:
    rule: str
    severity: str
    file: str
    line: int
    search: str
    issue: str
    fix: str


SEV_ORDER = {"FAIL": 0, "WARN": 1, "INFO": 2}


class VenueChecker:
    def __init__(self, root, profile):
        self.root = os.path.abspath(root)
        self.profile = profile
        self.findings = []
        self.executed = []
        self.tex_files = []
        self.bib_files = []
        self.sources = []  # (path, kind, text)
        self.full_text = ""
        self.abstract = ""
        self.venue = "unknown"

    def rel(self, p):
        try:
            return os.path.relpath(p, self.base)
        except ValueError:
            return p

    def add(self, rule, sev, file, line, search, issue, fix):
        self.findings.append(Finding(rule, sev, self.rel(file), line, snippet(search), issue, fix))

    def mark(self, rule):
        if rule not in self.executed:
            self.executed.append(rule)

    def collect(self):
        if os.path.isfile(self.root):
            self.base = os.path.dirname(self.root)
            files = [self.root]
        else:
            self.base = self.root
            files = []
            for dp, dn, fn in os.walk(self.root):
                dn[:] = [d for d in dn if d not in (".git", "paper_review_output", "node_modules", "__pycache__")]
                for f in fn:
                    files.append(os.path.join(dp, f))
        for p in sorted(files):
            ext = os.path.splitext(p)[1].lower()
            if ext == ".tex":
                raw = read_text(p)
                self.tex_files.append(p)
                body = strip_tex_comments(raw)
                m = re.search(r"\\begin\{document\}(.*)", raw, re.S)
                body_main = strip_tex_comments(m.group(1)) if m else body
                self.sources.append((p, "tex", raw, body_main))
            elif ext == ".bib":
                self.bib_files.append(p)
            elif ext in (".md", ".markdown", ".txt"):
                t = read_text(p)
                self.sources.append((p, ext[1:], t, t))
            elif ext == ".docx":
                t = docx_text(p)
                if t.strip():
                    self.sources.append((p, "docx", t, t))
        self.full_text = "\n\n".join(s[3] for s in self.sources)
        self.abstract = self._extract_abstract()
        self.venue = self._detect_venue()

    def _extract_abstract(self):
        for p, kind, raw, body in self.sources:
            if kind == "tex":
                m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", body, re.S)
                if m:
                    return re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^{}]*\})?", " ", m.group(1))
            else:
                m = re.search(r"(?im)^#{1,3}\s*(?:abstract|summary)\s*:?\s*$", body)
                if m:
                    rest = body[m.end():]
                    nxt = re.search(r"(?m)^#{1,3}\s+\S", rest)
                    return rest[: nxt.start()] if nxt else rest[:4000]
                m = re.search(r"(?is)\babstract\b\s*[:\-–]\s*(.{50,3000}?)(?:\n\s*\n|\n#{1,3}\s)", body)
                if m:
                    return m.group(1)
        return ""

    def _detect_venue(self):
        hay = (self.root + " " + " ".join(os.path.basename(p) for p in self.tex_files)).lower()
        head = " ".join(s[2] for s in self.sources if s[1] == "tex")[:5000].lower()
        text = (hay + " " + head).lower()
        patterns = [
            ("neurips", r"neurips"),
            ("icml", r"icml"),
            ("cvpr", r"cvpr"),
            ("iclr", r"iclr"),
            ("nature", r"nature"),
            ("cell", r"cell press|star methods|\bcell\b"),
            ("plos", r"plos"),
            ("elife", r"elife"),
            ("bioinformatics", r"bioinformatics"),
            ("jama", r"jama"),
            ("lancet", r"lancet"),
            ("nejm", r"new england journal|nejm"),
            ("bmj", r"\bbmj\b"),
            ("miccai", r"miccai"),
            ("ismb", r"ismb|eccb"),
            ("recomb", r"recomb"),
        ]
        for name, pat in patterns:
            if re.search(pat, text):
                return name
        return "unknown"

    # ---------- helpers ----------
    def _first_line(self, pattern, flags=re.I):
        for p, kind, raw, body in self.sources:
            for i, ln in enumerate(body.splitlines(), 1):
                if re.search(pattern, ln, flags):
                    return p, i, ln
        return None

    def _has(self, pattern, flags=re.I):
        return re.search(pattern, self.full_text, flags) is not None

    def _count_words(self, text):
        plain = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^{}]*\})?", " ", text)
        plain = re.sub(r"[{}$~\\]", " ", plain)
        return len(plain.split())

    def _main_source(self):
        return self.sources[0][0] if self.sources else self.root

    # ---------- shared checks ----------
    def check_shared(self):
        self.mark("VENUE.COMMON.1")
        if not self.sources:
            self.add("VENUE.COMMON.1", "FAIL", self.root, 0, "(no text sources)",
                     "No readable text source (.tex/.md/.txt/.docx) found.",
                     "Provide source files or extracted text; PDF-only checks are limited to visual/text heuristics.")
        if self.abstract.strip():
            words = self._count_words(self.abstract)
            self.add("VENUE.COMMON.1", "INFO", self._main_source(), 0, self.abstract[:120],
                     f"Abstract word count ≈ {words} words (heuristic extraction; verify exact count in source).",
                     "Compare against the venue profile / official author guide limit.")

    # ---------- ML conference ----------
    def check_ml(self):
        for r in ["VENUE.ML.7", "VENUE.ML.3", "VENUE.ML.4", "VENUE.ML.6", "VENUE.ML.1", "VENUE.ML.2", "VENUE.ML.9", "VENUE.ML.10"]:
            self.mark(r)
        main = self._main_source()

        # abstract
        if self.abstract.strip():
            words = self._count_words(self.abstract)
            sents = len([x for x in re.split(r"[.!?]\s+", self.abstract.strip()) if x.strip()])
            if words > 250:
                p, i, ln = self._first_line(r"\\begin\{abstract\}", re.S) or (main, 0, self.abstract[:90])
                self.add("VENUE.ML.7", "WARN", p, i, ln,
                         f"Abstract ≈{words} words — longer than typical ML conference abstracts (aim ~150–250; ICML suggests 4–6 sentences).",
                         "Tighten to a single paragraph of 4–6 sentences.")
            if re.search(r"\\(?:cite[pt]?|ref)\{|\[\d+\]", self.abstract):
                self.add("VENUE.ML.7", "WARN", main, 0, self.abstract[:90],
                         "Abstract contains citations/references; ML conference abstracts are normally unreferenced.",
                         "Remove citations from the abstract.")
            if sents and (sents < 3 or sents > 9):
                self.add("VENUE.ML.7", "INFO", main, 0, self.abstract[:90],
                         f"Abstract has ≈{sents} sentences (ICML suggests 4–6).", "Check sentence count against venue advice.")
        else:
            self.add("VENUE.ML.7", "WARN", main, 0, "(abstract not found)",
                     "Could not locate an abstract section.", "Verify the abstract heading/format.")

        # template
        head = " ".join(s[2] for s in self.sources if s[1] == "tex")[:5000]
        if self.tex_files and not re.search(r"(neurips|icml|cvpr|iclr|eccv|aaai)[a-z0-9_\-]*\.sty|\\documentclass", head, re.I):
            self.add("VENUE.ML.2", "WARN", main, 0, head[:90],
                     "Could not detect a venue style file / documentclass (verify official template, margins, fonts).",
                     "Use the official venue .sty and do not modify layout parameters.")
        if self.tex_files and not re.search(r"(neurips|icml|cvpr|iclr|eccv|aaai)", head, re.I):
            self.add("VENUE.ML.2", "INFO", main, 0, head[:90],
                     "Venue style file not detected in preamble.", "Confirm you are using the official template.")

        # page limit hint
        pdfs = []
        if os.path.isdir(self.root):
            for dp, dn, fn in os.walk(self.root):
                for f in fn:
                    if f.lower().endswith(".pdf"):
                        pdfs.append(os.path.join(dp, f))
        if pdfs:
            self.add("VENUE.ML.1", "INFO", pdfs[0], 0, os.path.basename(pdfs[0]),
                     "PDF found — verify main-body page count against the current CFP (e.g., ICML 8, CVPR 8, NeurIPS 9; figures/tables count).",
                     "Count content pages in the compiled PDF excluding references/appendix per venue rules.")
        else:
            self.add("VENUE.ML.1", "INFO", main, 0, "(no PDF found)",
                     "No compiled PDF found — page limit cannot be checked automatically.",
                     "Compile the PDF and count content pages against the current CFP.")

        # anonymization heuristics
        if self._has(r"\\section\*?\{[^{}]*acknowledg", re.I):
            p, i, ln = self._first_line(r"\\section\*?\{[^{}]*acknowledg", re.I)
            self.add("VENUE.ML.3", "WARN", p, i, ln,
                     "Acknowledgements section present in a double-blind submission (may reveal identity).",
                     "Remove acknowledgements in the anonymized submission.")
        for m in re.finditer(r"https?://(?:www\.)?github\.com/[^\s\})]+", self.full_text, re.I):
            line = self.full_text[:m.start()].count("\n") + 1
            self.add("VENUE.ML.3", "INFO", main, line, m.group(0),
                     "GitHub link found — ensure it is anonymous for double-blind review (or use anonymized supplementary).",
                     "Use an anonymized repository link during review.")
        if self._has(r"\b(our previous work|our prior work|we previously)\b", re.I):
            p, i, ln = self._first_line(r"\b(our previous work|our prior work|we previously)\b", re.I)
            self.add("VENUE.ML.3", "WARN", p, i, ln,
                     "Self-referential phrasing may break anonymity.", "Use third-person citation and anonymous phrasing.")

        # mandatory forms
        venue = self.venue
        has_checklist = self._has(r"NeurIPS\s+Paper\s+Checklist|Paper\s+Checklist")
        has_impact = self._has(r"Impact\s+Statement")
        has_compute = self._has(r"Compute\s+Reporting|compute\s+budget|computational\s+resources")
        has_ethics = self._has(r"Ethics\s+Statement|Broader\s+Impact|ethical\s+considerations")
        if venue == "neurips" and not has_checklist:
            self.add("VENUE.ML.4", "FAIL", main, 0, "NeurIPS Paper Checklist",
                     "NeurIPS Paper Checklist not detected (mandatory; missing checklist risks desk rejection).",
                     "Include the official NeurIPS Paper Checklist section after references.")
        if venue == "icml" and not has_impact:
            self.add("VENUE.ML.4", "FAIL", main, 0, "Impact Statement",
                     "ICML Impact Statement not detected (required for Main Track).",
                     "Add an unnumbered 'Impact Statement' section before references.")
        if venue == "cvpr" and not has_compute:
            self.add("VENUE.ML.4", "WARN", main, 0, "Compute Reporting Form",
                     "CVPR Compute Reporting Form not mentioned/detected.",
                     "Complete the CVPR Compute Reporting Form with the submission.")
        if venue in ("neurips", "icml", "cvpr") and has_checklist:
            self.add("VENUE.ML.4", "INFO", main, 0, "NeurIPS Paper Checklist", "Checklist detected.", "Verify every item is answered honestly.")
        if venue in ("neurips", "icml", "cvpr") and has_impact:
            self.add("VENUE.ML.4", "INFO", main, 0, "Impact Statement", "Impact Statement detected.", "Ensure it is an unnumbered section before references.")
        if not has_ethics:
            self.add("VENUE.ML.10", "INFO", main, 0, "Ethics / Broader Impact",
                     "No ethics/broader-impact statement detected (required depending on venue).",
                     "Add ethics/broader impact discussion per venue policy.")
        if not self._has(r"limitation", re.I):
            self.add("VENUE.ML.10", "INFO", main, 0, "Limitations",
                     "No limitations discussion detected.", "Add a limitations section (NeurIPS checklist asks about it).")

        # contribution bullets / teaser
        intro = self.full_text
        m = re.search(r"\\section\*?\{[^{}]*introduction[^{}]*\}(.*?)\\section", intro, re.S | re.I)
        if m:
            seg = m.group(1)
            if re.search(r"contribution", seg, re.I):
                self.add("VENUE.ML.7", "INFO", main, 0, snippet(seg[:120]),
                         "Introduction mentions contributions — verify they are explicit and 2–3 sentences (G.2).",
                         "Keep contribution statement sharp; bullets optional.")
            else:
                self.add("VENUE.ML.7", "INFO", main, 0, snippet(seg[:120]),
                         "No explicit 'contribution' statement detected in the Introduction (G.2 expects clear contributions).",
                         "State the most significant contributions explicitly.")
        figs = list(re.finditer(r"\\begin\{figure", self.full_text))
        first_sec = re.search(r"\\section", self.full_text)
        if figs and first_sec and figs[0].start() < first_sec.start():
            self.add("VENUE.ML.2", "INFO", main, 0, "figure before first \\section",
                     "Figure before the first section detected — likely a teaser figure; verify it is self-explanatory.",
                     "Check Figure 1 teaser clarity per Figure Guide.")
        elif not figs and "figure" in self.full_text[:2000].lower():
            pass

        # bib / arXiv
        bib_text = "\n".join(read_text(p) for p in self.bib_files)
        n_entries = len(re.findall(r"@\w+\s*\{", bib_text))
        n_arxiv = len(re.findall(r"(?i)arxiv", bib_text))
        if n_entries:
            self.add("VENUE.ML.6", "INFO", self.bib_files[0], 0, f"{n_entries} bib entries, {n_arxiv} mention arXiv",
                     f"{n_entries} bib entries found; {n_arxiv} entries mention arXiv — check whether published versions exist.",
                     "Replace arXiv-only entries with peer-reviewed versions where available; verify each entry.")
        if self._has(r"\\section\*?\{[^{}]*related work", re.I) and not self._has(r"\\citet|\\citep"):
            self.add("VENUE.ML.6", "INFO", main, 0, "Related Work",
                     "Related Work section present; verify citation commands and bib style.", "Use \\citet/\\citep correctly (C.5).")

        self.add("VENUE.ML.9", "INFO", main, 0, "(LLM policy)",
                 "Check the venue's current LLM-use policy (varies yearly).", "WebFetch the official CFP / handbook and record in phase0_scope.md.")
        self.add("VENUE.ML.8", "INFO", main, 0, "(compute disclosure)",
                 "Verify compute/resource disclosure if required by the venue.", "Report GPU hours / budget if required.")

    # ---------- Biomedical journal ----------
    def check_biomed(self):
        for r in ["VENUE.BIO.1", "VENUE.BIO.2", "VENUE.BIO.3", "VENUE.BIO.4", "VENUE.BIO.5", "VENUE.BIO.6",
                  "VENUE.BIO.7", "VENUE.BIO.8", "VENUE.BIO.9", "VENUE.BIO.10", "VENUE.BIO.11", "VENUE.BIO.12",
                  "VENUE.BIO.13", "VENUE.BIO.14", "VENUE.BIO.15"]:
            self.mark(r)
        main = self._main_source()
        venue = self.venue

        # abstract
        if self.abstract.strip():
            words = self._count_words(self.abstract)
            structured_fields = re.findall(
                r"(?im)^\s*\*{0,2}(Background|Objectives?|Methods?|Results?|Conclusions?|Findings|Interpretation|Funding|Importance|Design|Setting|Participants|Main Outcomes and Measures|Motivation|Availability and Implementation|Contact|Supplementary Information|Summary)\s*[:：]",
                self.abstract)
            if venue in ("jama", "lancet", "nejm", "bmj"):
                if not structured_fields:
                    self.add("VENUE.BIO.1", "WARN", main, 0, self.abstract[:90],
                             f"{venue.upper()}-style journals require a structured abstract (250–350 words: Background/Methods/Results/Conclusions or journal-specific headings).",
                             "Restructure the abstract with the venue's required headings.")
                if words > 350:
                    self.add("VENUE.BIO.1", "WARN", main, 0, self.abstract[:90], f"Abstract ≈{words} words exceeds ~350-word medical journal limit.", "Shorten.")
            elif venue == "bioinformatics":
                need = ["Motivation", "Results", "Availability and Implementation"]
                missing = [f for f in need if not any(x.lower() == f.lower() for x in structured_fields)]
                if missing:
                    self.add("VENUE.BIO.1", "WARN", main, 0, self.abstract[:90],
                             f"Bioinformatics structured abstract fields missing: {', '.join(missing)} (Motivation/Results/Availability and Implementation/Contact/Supplementary Information).",
                             "Use the structured abstract headings.")
                if words > 150:
                    self.add("VENUE.BIO.1", "WARN", main, 0, self.abstract[:90], f"Abstract ≈{words} words exceeds Bioinformatics ~150-word recommendation.", "Shorten.")
            else:
                if words > 300:
                    self.add("VENUE.BIO.1", "WARN", main, 0, self.abstract[:90], f"Abstract ≈{words} words exceeds 300 words (PLOS limit) and typical Nature/Cell ~150-word guidance.", "Shorten to venue limit.")
                elif 160 < words <= 300:
                    self.add("VENUE.BIO.1", "INFO", main, 0, self.abstract[:90], f"Abstract ≈{words} words — check venue limit (Nature/Cell/NMI ~150; PLOS ≤300).", "Confirm against venue guide.")
                if len(structured_fields) >= 2:
                    self.add("VENUE.BIO.1", "INFO", main, 0, self.abstract[:90], "Structured abstract headings detected — confirm the target venue allows/requires them.", "Keep only if venue requires.")
            if re.search(r"\\(?:cite[pt]?|ref)\{|\[\d+\]|\(\w+ et al\.,? \d{4}\)", self.abstract):
                self.add("VENUE.BIO.1", "WARN", main, 0, self.abstract[:90],
                         "Abstract contains citations — most biomedical journals (Nature/Cell/PLOS/NMI) prohibit references in the abstract.",
                         "Remove citations from the abstract (verify venue rule).")
        else:
            self.add("VENUE.BIO.1", "WARN", main, 0, "(abstract not found)", "Could not locate an abstract.", "Verify abstract heading/format.")

        # structure
        sections = []
        for p, kind, raw, body in self.sources:
            if kind == "tex":
                for m in re.finditer(r"\\section\*?\{([^{}]+)\}", body):
                    sections.append((m.group(1), m.start(), p))
        sec_names = [s[0].lower() for s in sections]
        has_results = any("result" in s for s in sec_names)
        has_disc = any("discussion" in s for s in sec_names)
        has_methods = any(("method" in s or "experimental procedure" in s or "star method" in s) for s in sec_names)
        if sections:
            if not has_results and not has_disc:
                self.add("VENUE.BIO.3", "WARN", main, 0, ", ".join(s[0] for s in sections)[:90],
                         "No Results/Discussion section detected — biomedical journals expect IMRAD or Results-first structure.",
                         "Use Introduction → Results → Discussion → Methods (or venue's STAR Methods).")
            if any("related work" in s for s in sec_names):
                self.add("VENUE.BIO.3", "INFO", main, 0, "Related Work",
                         "Standalone 'Related Work' section detected — uncommon in biomedical journals (usually integrated into Introduction/Discussion).",
                         "Consider integrating related work unless the venue is a computational track.")
            res_idx = next((i for i, s in enumerate(sec_names) if "result" in s), None)
            met_idx = next((i for i, s in enumerate(sec_names) if "method" in s or "experimental procedure" in s), None)
            if res_idx is not None and met_idx is not None and met_idx < res_idx:
                self.add("VENUE.BIO.3", "INFO", main, 0, sec_names[met_idx],
                         "Methods appears before Results (IMRAD/medical style). Nature/eLife/PLOS Comp Biol place Methods after Discussion; verify your venue.",
                         "Move Materials and Methods after Discussion if the venue follows Results-first format.")
        pdfs = []
        if os.path.isdir(self.root):
            for dp, dn, fn in os.walk(self.root):
                for f in fn:
                    if f.lower().endswith(".pdf"):
                        pdfs.append(os.path.join(dp, f))
        if pdfs:
            pass

        # word count & display items
        words_all = self._count_words(self.full_text)
        n_figs = len(re.findall(r"\\begin\{figure", self.full_text)) + len(re.findall(r"!\[[^\]]*\]\(", self.full_text))
        n_tabs = len(re.findall(r"\\begin\{table", self.full_text))
        if words_all > 7000:
            self.add("VENUE.BIO.2", "WARN", main, 0, f"≈{words_all} words total",
                     f"Total text ≈{words_all} words — likely exceeds venue main-text limits (Nature ~3,000; Nature Methods ~2,500–3,500; Cell ~7,000).",
                     "Estimate main-text word count excluding Methods/references/captions and compare with the official guide.")
        else:
            self.add("VENUE.BIO.2", "INFO", main, 0, f"≈{words_all} words total (raw)",
                     f"Raw text ≈{words_all} words (includes refs/captions); compare main-text count with venue limit.",
                     "Compute main-text words excluding Methods/references/captions.")
        if n_figs + n_tabs > 6:
            self.add("VENUE.BIO.2", "WARN", main, 0, f"{n_figs} figures + {n_tabs} tables",
                     f"{n_figs} figures + {n_tabs} tables detected — many biomedical journals cap display items (Nature/Cell/Nature Methods: ≤6 main display items; extras as Extended Data/Supplementary).",
                     "Move extra display items to Extended Data / Supplementary or merge panels.")

        # statistics reporting
        has_n = self._has(r"\bn\s*=|sample size|number of (mice|animals|patients|cells|samples|replicates)|biological replicate")
        has_p = self._has(r"\b[Pp]\s*[<>=]\s*0?\.\d")
        has_err = self._has(r"\b(SD|SEM|s\.d\.|s\.e\.m\.|confidence interval|\bCI\b|mean\s*±|median|IQR)\b")
        has_test = self._has(r"(t-test|t test|ANOVA|Wilcoxon|Mann[-– ]Whitney|chi-square|chi-squared|Fisher'?s exact|Kruskal[-– ]Wallis|mixed[- ]effects|logistic regression|linear regression|Mann[-– ]Whitney U|permutation test|bootstrap)")
        has_effect = self._has(r"effect size|Cohen'?s d|odds ratio|hazard ratio|relative risk|95%\s*(CI|confidence interval)")
        has_rep = self._has(r"biological replicate|technical replicate|independent experiments?")
        has_rand = self._has(r"randomi[sz]ed|randomi[sz]ation|blinded|blinding|allocation concealment")
        has_soft = self._has(r"GraphPad|Prism|SPSS|R version|RStudio|Python|scipy|statsmodels|MATLAB|ImageJ|Fiji")
        has_mult = self._has(r"Bonferroni|Benjamini|Hochberg|FDR|Tukey|Dunnett|multiple comparison|multiple testing")
        if not has_n:
            self.add("VENUE.BIO.4", "WARN", main, 0, "(no sample size expression found)",
                     "No sample size (n) reporting detected — biomedical journals require exact n per group and what n represents.",
                     "Report exact n per group/condition and whether biological or technical replicates.")
        if has_p and not has_test:
            self.add("VENUE.BIO.4", "WARN", main, 0, "(P value without test name)",
                     "P values appear without a named statistical test.", "Name the test, one/two-sided, alpha, and assumptions.")
        if not has_test and has_n:
            self.add("VENUE.BIO.4", "INFO", main, 0, "(no stat test name found)",
                     "No statistical test name detected — if inferential statistics are used, name the test and corrections.",
                     "State test names, assumptions, multiple-comparison corrections.")
        if not has_err:
            self.add("VENUE.BIO.4", "INFO", main, 0, "(no error-bar definition found)",
                     "No error-bar/center-dispersion definition (SD/SEM/CI/mean/median) detected.",
                     "Define error bars and center measure in figure legends and Methods.")
        if not has_effect:
            self.add("VENUE.BIO.4", "INFO", main, 0, "(no effect size / CI found)",
                     "No effect size or confidence interval detected (Nature Portfolio Reporting Summary expects effect sizes where applicable).",
                     "Report effect sizes and 95% CIs in addition to P values.")
        if not has_rep:
            self.add("VENUE.BIO.4", "INFO", main, 0, "(no replicate type found)",
                     "No explicit biological vs technical replicate statement detected.",
                     "Define replicate type and n in Methods and legends.")
        if not has_rand:
            self.add("VENUE.BIO.4", "INFO", main, 0, "(no randomization/blinding found)",
                     "No randomization/blinding statement detected (expected for animal/clinical studies).",
                     "Report randomization, blinding, inclusion/exclusion criteria, sample-size rationale.")
        if has_p and not has_soft:
            self.add("VENUE.BIO.4", "INFO", main, 0, "(no software/version found)",
                     "No statistical software/version detected.", "Report software and version used.")
        if has_p and not has_mult:
            self.add("VENUE.BIO.4", "INFO", main, 0, "(no multiple-comparison correction found)",
                     "No multiple-comparison correction mentioned.", "State correction method if multiple comparisons were made.")
        if self._has(r"p\s*<\s*0\.05\s*[),.;]|(?<![<>=])p\s*=\s*0\.0+\s*[,.;]|\bns\b", re.I):
            self.add("VENUE.BIO.4", "INFO", main, 0, "P value formatting",
                     "Check that exact P values are reported (not only thresholds/'ns'); report test statistics, df, effect sizes, CIs.",
                     "Use exact P values (p = 0.023) unless p < 0.001.")

        # figures: scale bar / blots / panel labels
        has_scale_need = self._has(r"microscop|confocal|fluorescence|immunofluorescence|histolog|staining|scale bar")
        has_scale = self._has(r"scale bar|scale bars")
        if has_scale_need and not has_scale:
            self.add("VENUE.BIO.5", "WARN", main, 0, "(microscopy without scale bar)",
                     "Microscopy-related text detected but no 'scale bar' mention — scale bars are required in the figure and defined in the legend.",
                     "Add scale bars to microscopy panels and state lengths in legends.")
        if self._has(r"western blot|immunoblot|\bgel\b") and not self._has(r"marker|molecular weight|ladder|uncropped"):
            self.add("VENUE.BIO.5", "INFO", main, 0, "(blot without marker mention)",
                     "Gel/blot-related text detected without marker/uncropped-image mention.",
                     "Include molecular-weight markers and provide uncropped images/source data per venue.")
        if venue == "cell" and not self._has(r"Key Resources Table|RRID"):
            self.add("VENUE.BIO.10", "FAIL", main, 0, "Key Resources Table / RRID",
                     "Cell Press STAR Methods requires a Key Resources Table with RRIDs.", "Add the Key Resources Table and RRIDs.")
        elif not self._has(r"Key Resources Table|RRID"):
            self.add("VENUE.BIO.10", "INFO", main, 0, "RRID",
                     "No Key Resources Table / RRID detected (required by Cell Press and some other journals).",
                     "Add KRT/RRIDs if the target venue requires them.")

        # declarations
        def decl(rule, pattern, name, sev_missing, fix, alt=None):
            if self._has(pattern) or (alt and self._has(alt)):
                return True
            self.add(rule, sev_missing, main, 0, name, f"{name} not detected.", fix)
            return False

        decl("VENUE.BIO.6", r"Data Availability|Data and Code Availability|Availability of data|Data accessibility",
             "Data Availability Statement", "FAIL",
             "Add a Data Availability Statement with repository names, accession numbers/DOIs, and access conditions.",
             r"data are available|data available")
        decl("VENUE.BIO.7", r"Code Availability|Code and Data Availability|Data and Code Availability|software availability|source code",
             "Code Availability Statement", "WARN",
             "Add a Code Availability statement with repository URL, version/DOI, license, and usage instructions.",
             r"github\.com|zenodo\.org|code is available")
        decl("VENUE.BIO.8", r"IRB|IACUC|ethics committee|ethical approval|ethics approval|institutional review board|informed consent|clinical trial registration|ClinicalTrials\.gov|EudraCT|ChiCTR|\bNCT\d",
             "Ethics approval / consent / trial registration", "WARN",
             "Add ethics approval numbers (IRB/IACUC), informed consent, and clinical trial registration if applicable.")
        if (self._has(r"patient|human subject|volunteer|clinical trial|cohort|participants") or self._has(r"\bmice\b|\bmouse\b|\brats?\b|\banimal")) and not self._has(r"IRB|IACUC|ethics committee|ethical approval|ethics approval|informed consent|ClinicalTrials\.gov|EudraCT|ChiCTR|\bNCT\d"):
            self.add("VENUE.BIO.8", "FAIL", main, 0, "(human/animal study without ethics statement)",
                     "Human/animal study terms detected but no ethics approval/consent statement found.",
                     "Provide IRB/IACUC approval numbers, consent statement, and trial registration if applicable.")
        decl("VENUE.BIO.11", r"Author Contributions|Author contributions|CRediT",
             "Author Contributions", "WARN", "Add an Author Contributions statement (CRediT or venue format).")
        decl("VENUE.BIO.11", r"Competing Interests|Conflict of Interest|Conflicts of Interest|Declaration of Interests|Declaration of Competing Interest",
             "Competing Interests", "WARN", "Add a Competing Interests / Declaration of Interests statement.")
        decl("VENUE.BIO.11", r"Funding|Financial Support|Grant|supported by",
             "Funding", "WARN", "Add a Funding statement with grant numbers.")
        decl("VENUE.BIO.11", r"Acknowledg",
             "Acknowledgements", "INFO", "Add Acknowledgements if appropriate.")
        if venue == "nature" or self._has(r"nature portfolio|reporting summary", re.I):
            if not self._has(r"Reporting Summary"):
                self.add("VENUE.BIO.11", "WARN", main, 0, "Reporting Summary",
                         "Nature Portfolio Reporting Summary not mentioned/detected.",
                         "Complete the Reporting Summary (Statistics / Software and code / Data).")
        if not self._has(r"\bLLM\b|large language model|generative AI|AI-assisted"):
            self.add("VENUE.BIO.11", "INFO", main, 0, "(LLM/AI use disclosure)",
                     "No LLM/AI-use disclosure detected (check venue policy).", "Add disclosure if required by the journal.")

        # venue-specific extras
        if venue == "plos" and not self._has(r"Author Summary"):
            self.add("VENUE.BIO.12", "FAIL", main, 0, "Author Summary",
                     "PLOS Computational Biology requires an Author Summary (150–200 words).", "Add an Author Summary after the Abstract.")
        if not self._has(r"Author Summary"):
            self.add("VENUE.BIO.12", "INFO", main, 0, "Author Summary", "No Author Summary detected (required by PLOS Comp Biol).", "Add if targeting PLOS Computational Biology.")
        if venue == "cell" and not self._has(r"Highlights"):
            self.add("VENUE.BIO.12", "WARN", main, 0, "Highlights", "Cell Press requires Highlights (3–4 bullets, ≤85 characters).", "Add Highlights as a separate editable file/section.")
        if not self._has(r"Highlight"):
            self.add("VENUE.BIO.12", "INFO", main, 0, "Highlights", "No Highlights detected (required by Cell Press journals).", "Add if targeting a Cell Press journal.")
        if not self._has(r"Graphical Abstract|graphical abstract"):
            self.add("VENUE.BIO.12", "INFO", main, 0, "Graphical Abstract", "No Graphical Abstract mention detected.", "Add if required (Cell Press: 1200×1200 px, 300 dpi).")
        if not self._has(r"Keywords"):
            self.add("VENUE.BIO.12", "INFO", main, 0, "Keywords", "No keywords detected.", "Add keywords if required by venue.")

        # reporting guideline
        study = None
        if self._has(r"randomi[sz]ed controlled trial|\bRCT\b|randomly assigned"):
            study = "CONSORT"
        elif self._has(r"systematic review|meta-analysis"):
            study = "PRISMA"
        elif self._has(r"\bmice\b|\bmouse\b|\brats?\b|\banimal model|animal experiment"):
            study = "ARRIVE"
        elif self._has(r"diagnostic accuracy|sensitivity and specificity"):
            study = "STARD"
        elif self._has(r"prediction model|prognostic model"):
            study = "TRIPOD"
        elif self._has(r"observational study|cohort study|case-control|cross-sectional"):
            study = "STROBE"
        elif self._has(r"qualitative interview|focus group"):
            study = "COREQ"
        if study:
            if not self._has(study) and not (study == "ARRIVE" and self._has(r"ARRIVE")):
                self.add("VENUE.BIO.9", "WARN", main, 0, f"(study type suggests {study})",
                         f"Study type suggests the {study} reporting guideline, but '{study}' is not mentioned.",
                         f"Follow the {study} checklist and include the checklist/flow diagram as required.")
                # also note if other guideline cited
            else:
                self.add("VENUE.BIO.9", "INFO", main, 0, study, f"{study} mentioned — verify all checklist items and flow diagram.", "Attach the completed checklist.")
        else:
            self.add("VENUE.BIO.9", "INFO", main, 0, "(no study-type keywords)",
                     "Could not infer a reporting guideline from study-type keywords (check CONSORT/STROBE/PRISMA/ARRIVE/STARD/TRIPOD/COREQ).",
                     "Verify the applicable guideline manually.")

        # citation style
        bib_text = "\n".join(read_text(p) for p in self.bib_files)
        n_entries = len(re.findall(r"@\w+\s*\{", bib_text))
        if self._has(r"\\cite[pt]\{"):
            self.add("VENUE.BIO.13", "WARN", main, 0, "\\citep/\\citet",
                     "natbib author-year citation commands found — most biomedical journals (Nature/Cell/PLOS/medical) use Vancouver numbered citations; Bioinformatics/SCIMED uses author-year.",
                     "Match the target venue's citation style and reference-list format.")
        if re.search(r"\[\d+(?:[,\-–]\d+)*\]", self.full_text):
            self.add("VENUE.BIO.13", "INFO", main, 0, "numeric citations [n]",
                     "Numeric bracket citations detected — consistent with Vancouver-style venues (PLOS etc.).",
                     "Verify numbering order and reference list style.")
        if venue in ("nature", "cell", "plos", "jama", "lancet", "nejm", "bmj"):
            if n_entries > 60:
                self.add("VENUE.BIO.13", "INFO", self.bib_files[0] if self.bib_files else main, 0, f"{n_entries} bib entries",
                         f"{n_entries} bib entries — Nature/Cell main text usually 30–50; more may be allowed in Methods.",
                         "Check main-text reference count and move extra citations to Methods.")
            elif n_entries and n_entries < 25:
                self.add("VENUE.BIO.13", "INFO", self.bib_files[0], 0, f"{n_entries} bib entries",
                         f"Only {n_entries} bib entries — verify related work coverage.", "Check whether key prior work is missing.")

        # hype words
        for m in re.finditer(r"\b(novel|for the first time|unprecedented|groundbreaking|revolutionary|paradigm[- ]shifting)\b", self.full_text, re.I):
            ln = self.full_text[:m.start()].count("\n") + 1
            line_txt = self.full_text.splitlines()[ln - 1] if ln - 1 < len(self.full_text.splitlines()) else m.group(0)
            self.add("VENUE.BIO.14", "WARN", main, ln, line_txt,
                     f"Promotional word '{m.group(0)}' — biomedical journals (e.g., Nature Machine Intelligence) discourage novelty hype.",
                     "Rephrase to a concrete, evidence-qualified statement.")

        # supplementary naming
        if self._has(r"Supplementary Materials|Supplemental Material") and not self._has(r"Extended Data|Supporting Information|Supplementary Information"):
            self.add("VENUE.BIO.15", "INFO", main, 0, "Supplementary Materials",
                     "Supplementary naming detected — check venue-specific naming (Extended Data / Supplementary Information / Supporting Information).",
                     "Use the venue's required naming and cite consistently.")

    def run(self):
        self.collect()
        self.check_shared()
        if self.profile == "ml-conference":
            self.check_ml()
        else:
            self.check_biomed()
        return self.report()

    def report(self):
        counts = {"FAIL": 0, "WARN": 0, "INFO": 0}
        for f in self.findings:
            counts[f.severity] += 1
        findings = sorted(self.findings, key=lambda f: (SEV_ORDER[f.severity], f.rule, f.file, f.line))
        rules_with_issue = {f.rule for f in findings if f.severity in ("FAIL", "WARN")}
        passed = [r for r in self.executed if r not in rules_with_issue]

        out = []
        out.append("# Phase 2 — Venue Layer Checks\n")
        out.append(f"- Date: {date.today().isoformat()}")
        out.append(f"- Root scanned: `{self.base}`")
        out.append(f"- Requested profile: `{self.profile}`")
        out.append(f"- Detected venue hint: `{self.venue}`")
        out.append(f"- **Summary**: 🔴 FAIL: {counts['FAIL']} | 🟡 WARN: {counts['WARN']} | 🔵 INFO: {counts['INFO']} | rules checked without FAIL/WARN: {len(passed)}")
        out.append("\n> HEURISTIC preliminary venue checks. Agents must verify every finding, check official venue guidelines (WebFetch when available), and perform all semantic/visual checks. Absence of a finding is NOT proof of compliance.\n")
        out.append("## Findings\n")
        out.append("| # | Rule | Severity | File:Line | Searchable string | Issue | Suggested fix |")
        out.append("|---|---|---|---|---|---|---|")
        for idx, f in enumerate(findings, 1):
            sev = {"FAIL": "🔴 FAIL", "WARN": "🟡 WARN", "INFO": "🔵 INFO"}[f.severity]
            sf = f.file + (f":{f.line}" if f.line else "")
            search = f.search.replace("|", "\\|")
            issue = f.issue.replace("|", "\\|")
            fix = f.fix.replace("|", "\\|")
            out.append(f"| {idx} | {f.rule} | {sev} | `{sf}` | `{search}` | {issue} | {fix} |")
        out.append("\n## Rules Executed Without FAIL/WARN\n")
        out.append(", ".join(passed) if passed else "(none)")
        out.append("\n## Not Covered by This Script (must be checked by Agents)\n")
        out.append("All visual/layout checks (page count, fonts, figure quality, capacity, cover labels), semantic consistency, exact statistics verification (n, p, effect sizes), ethics/trial details, reference authenticity verification (WebSearch), and venue-specific rules not listed above.\n")
        return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Venue-layer preliminary checks for academic-paper-review skill")
    ap.add_argument("path", help="Paper directory or single file")
    ap.add_argument("--profile", default="ml-conference", choices=["ml-conference", "biomed-journal"])
    ap.add_argument("--out", default=None, help="Write markdown report to this path")
    args = ap.parse_args()
    if not os.path.exists(args.path):
        print(f"Error: path not found: {args.path}", file=sys.stderr)
        return 1
    report = VenueChecker(args.path, args.profile).run()
    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(report)
        print(f"Wrote {args.out}")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
