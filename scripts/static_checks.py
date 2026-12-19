#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Static (programmatic) checks for academic-paper-review skill.
Python standard library only.

Usage:
    python3 static_checks.py <paper_dir_or_file> [--out phase2_results.md]

Scans .tex (body), .bib, .md/.markdown/.txt, and .docx (plain text via zip).
These are PRELIMINARY checks: every finding must be re-checked by the review
agents; absence of a finding is NOT proof of compliance.
"""

import argparse
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from datetime import date


@dataclass
class Finding:
    rule: str
    severity: str  # FAIL / WARN / INFO
    file: str
    line: int
    search: str
    issue: str
    fix: str


SEV_ORDER = {"FAIL": 0, "WARN": 1, "INFO": 2}


def snippet(s, n=90):
    s = re.sub(r"\s+", " ", s.strip())
    return (s[: n - 1] + "…") if len(s) > n else s


def strip_tex_comments(text):
    """Replace TeX comments with spaces but keep line structure."""
    out = []
    for line in text.splitlines():
        res, i, n = [], 0, len(line)
        while i < n:
            if line[i] == "\\" and i + 1 < n:
                res.append(line[i : i + 2])
                i += 2
                continue
            if line[i] == "%":
                break
            res.append(line[i])
            i += 1
        out.append("".join(res))
    return "\n".join(out)


def read_text(path):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def docx_text(path):
    try:
        with zipfile.ZipFile(path) as z:
            xml = z.read("word/document.xml")
        root = ET.fromstring(xml)
        ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        paras = []
        for p in root.iter("{%s}p" % ns["w"]):
            txt = "".join(t.text or "" for t in p.iter("{%s}t" % ns["w"]))
            paras.append(txt)
        return "\n\n".join(paras)
    except Exception:
        return ""


class Checker:
    def __init__(self, root):
        self.root = os.path.abspath(root)
        self.findings = []
        self.executed = []
        self.tex_files = []
        self.bib_files = []
        self.text_files = []  # (path, kind, text)
        self.all_files = []

    # ---------- collection ----------
    def collect(self):
        if os.path.isfile(self.root):
            files = [self.root]
            self.base = os.path.dirname(self.root)
        else:
            files = []
            for dp, dn, fn in os.walk(self.root):
                dn[:] = [d for d in dn if d not in (".git", "paper_review_output", "node_modules", "__pycache__")]
                for f in fn:
                    files.append(os.path.join(dp, f))
            self.base = self.root
        self.all_files = sorted(files)
        for p in files:
            ext = os.path.splitext(p)[1].lower()
            if ext == ".tex":
                raw = read_text(p)
                self.tex_files.append(p)
                self.text_files.append((p, "tex", raw))
            elif ext == ".bib":
                self.bib_files.append(p)
            elif ext in (".md", ".markdown", ".txt"):
                self.text_files.append((p, "md", read_text(p)))
            elif ext == ".docx":
                txt = docx_text(p)
                if txt.strip():
                    self.text_files.append((p, "docx", txt))

    def add(self, rule, sev, file, line, search, issue, fix):
        self.findings.append(Finding(rule, sev, self.rel(file), line, snippet(search), issue, fix))

    def rel(self, p):
        try:
            return os.path.relpath(p, self.base)
        except ValueError:
            return p

    def mark(self, rule):
        if rule not in self.executed:
            self.executed.append(rule)

    def lines(self, path, kind, text):
        if kind == "tex":
            text = strip_tex_comments(text)
        return text.splitlines()

    # ---------- text-level checks ----------
    def check_text(self):
        rules = [
            "L.3", "L.4", "L.5", "L.7", "L.9", "L.10", "F.2", "F.3", "F.6", "F.7",
            "S.1", "S.4/S.5", "S.7", "S.10", "S.12", "AP.2", "AP.8", "SUB.3", "C.5", "C.8",
        ]
        for r in rules:
            self.mark(r)

        for path, kind, text in self.text_files:
            is_tex = kind == "tex"
            body = strip_tex_comments(text) if is_tex else text
            lines = body.splitlines()

            # L.3 praise words
            for i, ln in enumerate(lines, 1):
                for m in re.finditer(r"\b(novel|great|groundbreaking|revolutionary)\b", ln, re.I):
                    self.add("L.3", "WARN", path, i, ln,
                             f"Self-praising word '{m.group(1)}' (L.3 forbids novel/critical/great-like praise).",
                             "Use neutral wording (e.g., 'new', 'comprehensive' only if accurate) or state the concrete property.")

            # L.5 AI clichés
            guide_cliche = r"\b(delves?|delving|underscores?|underscored|underscoring)\b"
            extra_cliche = r"\b(meticulous(ly)?|pivotal|intricate|testament|showcas(e|es|ing)|leverage(s|d|ing)?|utilize(s|d|ing)?)\b"
            for i, ln in enumerate(lines, 1):
                for m in re.finditer(guide_cliche, ln, re.I):
                    self.add("L.5", "WARN", path, i, ln,
                             f"AI-sounding word '{m.group(0)}' (L.5).", "Replace with a plain, specific word.")
                for m in re.finditer(extra_cliche, ln, re.I):
                    self.add("L.5", "INFO", path, i, ln,
                             f"Possible AI-sounding / inflated word '{m.group(0)}' (L.5 heuristic).",
                             "Consider a plain, specific alternative.")

            # L.7 contractions
            for i, ln in enumerate(lines, 1):
                for m in re.finditer(r"\b(?:isn't|aren't|don't|doesn't|didn't|can't|won't|it's|that's|there's|we're|they're|we've|you're|wouldn't|shouldn't|couldn't|hasn't|haven't)\b", ln, re.I):
                    self.add("L.7", "FAIL", path, i, ln,
                             f"Contraction '{m.group(0)}' (L.7 forbids contractions).", "Expand the contraction (e.g., 'do not').")

            # L.9 e.g. / i.e. missing comma
            for i, ln in enumerate(lines, 1):
                for m in re.finditer(r"(?<![A-Za-z])(e\.g\.|i\.e\.)\s*(?!,)(?=\S)", ln):
                    after = ln[m.end():m.end() + 1]
                    if after in (")", ".", ";"):
                        continue
                    self.add("L.9", "WARN", path, i, ln,
                             f"'{m.group(1)}' should be followed by a comma (L.9).", f"Write '{m.group(1)}, '.")

            # L.4 unsupported 'commonly assumed' etc. (per sentence)
            for i, ln in enumerate(lines, 1):
                for sent in re.split(r"(?<=[.!?])\s+", ln):
                    if re.search(r"\b(commonly assumed|widely believed|widely accepted|it is well known|conventional wisdom)\b", sent, re.I):
                        if not re.search(r"\\cite|\]\(|\[\d", sent):
                            self.add("L.4", "WARN", path, i, sent,
                                     "Claim about 'commonly assumed / widely believed' without a citation in the same sentence (L.4).",
                                     "Add a citation establishing the assumption or rephrase.")

            # F.2 dashes (count occurrences)
            dash_hits = []
            dash_total = 0
            for i, ln in enumerate(lines, 1):
                cnt = len(re.findall(r"---", ln)) + len(re.findall(r"(?<![^-\w])--(?![^-\w])", ln))
                if cnt:
                    dash_hits.append((i, ln))
                    dash_total += cnt
            if dash_total > 4:
                for i, ln in dash_hits[:8]:
                    self.add("F.2", "WARN", path, i, ln,
                             f"Dash overuse: {dash_total} dash occurrences found (>4) (F.2).", "Remove or replace dashes with commas/periods.")

            # F.3 bold overuse
            for i, ln in enumerate(lines, 1):
                bolds = re.findall(r"\\textbf\{((?:[^{}]|\{[^{}]*\})*)\}|(\*\*[^*]+\*\*)", ln)
                contents = [a or b for a, b in bolds]
                if len(contents) >= 2 or any(len(c.split()) >= 8 for c in contents):
                    self.add("F.3", "WARN", path, i, ln,
                             "Excessive bold (multiple bold spans or a bold sentence) (F.3).", "Keep bold only for essential emphasis.")

            # F.6 precision
            for i, ln in enumerate(lines, 1):
                for m in re.finditer(r"(?<![\w.])\d+\.\d{3,}\s*%?", ln):
                    if re.search(r"\\(vspace|hspace|setlength|includegraphics|resizebox|scale)", ln):
                        continue
                    self.add("F.6", "WARN", path, i, ln,
                             f"Over-precise number '{m.group(0)}' (F.6: 81.23% -> 81.2%).", "Round to an appropriate precision.")

            # F.7 math-mode number consistency
            math_nums = len(re.findall(r"\$\d+(?:\.\d+)?\s*%?\$|\\\((\d+(?:\.\d+)?)\s*%\?\\\)", body))
            plain_pct = len(re.findall(r"(?<!\$)\b\d+\.\d+\s*%(?!\$)", body))
            if math_nums > 0 and plain_pct > 0:
                self.add("F.7", "WARN", path, 0, f"math-mode numbers={math_nums}, plain numbers={plain_pct}",
                         "Numbers appear in both math mode and plain text (F.7).",
                         "Use one style consistently within the main text and within tables.")

            # SUB.3 residual comments / annotations
            for i, ln in enumerate(lines, 1):
                if re.search(r"(\\todo\{|\\ab\{|\\note\{|\bTODO\b|\bFIXME\b)", ln):
                    self.add("SUB.3", "WARN", path, i, ln,
                             "Residual TODO/annotation macro found (SUB.3).", "Remove before submission.")
            if is_tex:
                raw_lines = text.splitlines()
                for i, ln in enumerate(raw_lines, 1):
                    if re.search(r"(?<!\\)%.*(\bTODO\b|\bFIXME\b|\bXXX\b)", ln):
                        self.add("SUB.3", "INFO", path, i, ln, "LaTeX comment with TODO/XXX (SUB.3).", "Remove stale comments before arXiv/submission.")

            # duplicate adjacent words
            for i, ln in enumerate(lines, 1):
                for m in re.finditer(r"\b([A-Za-z]{3,})\s+\1\b", ln, re.I):
                    if m.group(1).lower() in ("that", "had"):
                        pass
                    self.add("L.10", "WARN", path, i, ln,
                             f"Repeated word '{m.group(0)}' (possible typo, L.10).", "Delete the duplicated word.")

            # abbreviation first use (heuristic)
            if not is_tex or "\\begin{document}" in text:
                self._check_abbrev(path, body, is_tex)

        # ---- TeX-structure checks ----
        for path in self.tex_files:
            raw = read_text(path)
            body = strip_tex_comments(raw)
            self._check_tex_structure(path, raw, body)

    def _check_abbrev(self, path, body, is_tex):
        self.mark("L.8")
        allow = {"CVPR", "ICML", "ICLR", "NEURIPS", "ECCV", "ICCV", "AAAI", "ACL", "EMNLP",
                 "NAACL", "IJCAI", "KDD", "WWW", "SIGIR", "ICRA", "IROS", "PDF", "URL", "DOI",
                 "USA", "UK", "AI", "ML", "RL", "CV", "NLP", "IEEE", "ACM", "MIT", "ETH",
                 "GPT", "LLM", "LLMS"}
        tokens = {}
        for m in re.finditer(r"\b[A-Z]{2,}(?:-[A-Z0-9]+)?\b", body):
            tok = m.group(0)
            if tok in allow or len(tok) > 8:
                continue
            tokens.setdefault(tok, []).append(m.start())
        reported = 0
        for tok, positions in tokens.items():
            if len(positions) < 2:
                continue
            first = positions[0]
            window = body[max(0, first - 120): first + 40]
            if f"({tok})" in window or f"({tok}," in window:
                continue
            line_no = body[:first].count("\n") + 1
            line_txt = body.splitlines()[line_no - 1] if line_no - 1 < len(body.splitlines()) else tok
            self.add("L.8", "WARN", path, line_no, line_txt,
                     f"Abbreviation '{tok}' used {len(positions)} times without a definition '(... ({tok}))' at first use (L.8 heuristic).",
                     "Spell out the full name at first occurrence unless citing a specific prior work.")
            reported += 1
            if reported >= 15:
                break

    def _section_spans(self, body):
        """Return list of (level, title, start_pos, end_pos)."""
        heads = []
        for m in re.finditer(r"\\(section|subsection|subsubsection)\*?\{((?:[^{}]|\{[^{}]*\})*)\}", body):
            heads.append((m.group(1), m.group(2), m.start()))
        out = []
        for idx, (lvl, title, pos) in enumerate(heads):
            end = heads[idx + 1][2] if idx + 1 < len(heads) else len(body)
            out.append((lvl, title, pos, end))
        return out

    def _check_tex_structure(self, path, raw, body):
        for r in ["S.1", "S.7", "S.10", "S.12", "AP.2", "AP.8", "P.2"]:
            self.mark(r)

        # S.10 subsubsection
        for m in re.finditer(r"\\subsubsection\*?\{", body):
            ln = body[:m.start()].count("\n") + 1
            self.add("S.10", "FAIL", path, ln, body.splitlines()[ln - 1],
                     "Subsubsection used (S.10 forbids subsubsections).", "Use a paragraph heading or merge into the parent subsection.")

        spans = self._section_spans(body)
        # S.10 section with exactly one subsection
        for lvl, title, s, e in spans:
            if lvl != "section":
                continue
            subs = [h for h in spans if h[0] == "subsection" and s < h[2] < e]
            if len(subs) == 1:
                ln = body[:s].count("\n") + 1
                self.add("S.10", "WARN", path, ln, body.splitlines()[ln - 1],
                         f"Section '{title}' contains exactly one subsection (S.10).",
                         "Remove the lone subsection heading or add another subsection.")

        # S.7 related work
        for lvl, title, s, e in spans:
            if lvl == "section" and re.search(r"related\s+work", title, re.I):
                seg = body[s:e]
                paras = re.findall(r"\\paragraph\{", seg)
                subs = re.findall(r"\\subsection\*?\{", seg)
                if len(paras) > 4:
                    ln = body[:s].count("\n") + 1
                    self.add("S.7", "WARN", path, ln, body.splitlines()[ln - 1],
                             f"Related work uses {len(paras)} paragraphs (>4, S.7).", "Merge to 2-3 (max 4) paragraphs.")
                if subs:
                    ln = body[:s].count("\n") + 1
                    self.add("S.7", "WARN", path, ln, body.splitlines()[ln - 1],
                             "Related work uses subsections; S.7 recommends \\paragraph{} topics.", "Replace subsections with \\paragraph{}.")

        # S.1 abstract length
        m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", body, re.S)
        if m:
            words = len(re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^{}]*\})?", " ", m.group(1)).split())
            est = round(words / 12.0, 1)
            ln = body[:m.start()].count("\n") + 1
            if est > 17:
                self.add("S.1", "WARN", path, ln, m.group(1),
                         f"Abstract ≈{words} words ≈{est} lines at 12 words/line (>15-17 lines, S.1 heuristic; verify in PDF).",
                         "Shorten the abstract to fit 15-17 lines (single column).")
        # S.4 / S.5 limitations & failure cases presence
        if not re.search(r"limitation|failure case|failure mode|fails?\b", body, re.I):
            self.add("S.4/S.5", "WARN", path, 0, body[:80] or "(full text)",
                     "No mention of limitations or failure cases detected (S.4/S.5 heuristic).",
                     "Explicitly discuss limitations and (where relevant) show failure cases.")

        # S.12 paragraph lengths (rough)
        env_skip = re.compile(r"\\begin\{(figure|table|tabular|tabularx|algorithm|equation|align|align\*|gather|itemize|enumerate|thebibliography|verbatim|lstlisting)")
        chunks = re.split(r"\n\s*\n", body)
        chunk_spans = []
        pos = 0
        for ch in chunks:
            chunk_spans.append((pos, ch))
            pos += len(ch) + 2
        for start, ch in chunk_spans:
            if not ch.strip():
                continue
            if env_skip.search(ch) or re.match(r"\s*\\(section|subsection|subsubsection|paragraph|begin|end|bibliography|appendix)", ch):
                continue
            plain = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^{}]*\})?", " ", ch)
            plain = re.sub(r"[{}$~\\]", " ", plain)
            words = len(plain.split())
            if words == 0:
                continue
            est = words / 12.0
            ln = body[:start].count("\n") + 1
            if words < 30 and not re.match(r"\s*\\item", ch):
                self.add("S.12", "WARN", path, ln, ch,
                         f"Very short paragraph (~{words} words ≈{est:.1f} lines; <3 lines) (S.12 heuristic).",
                         "Merge with an adjacent paragraph unless intentionally a lead-in.")
            elif words > 190:
                self.add("S.12", "WARN", path, ln, ch,
                         f"Very long paragraph (~{words} words ≈{est:.0f} lines; >14 lines) (S.12 heuristic).",
                         "Split into paragraphs of one point each (5-8 lines each).")

        # AP.8 supplementary materials naming
        for m in re.finditer(r"\\section\*?\{([^{}]*(?:supplementary|supplemental)[^{}]*)\}", body, re.I):
            ln = body[:m.start()].count("\n") + 1
            self.add("AP.8", "WARN", path, ln, body.splitlines()[ln - 1],
                     "Appendix called 'supplementary materials' (AP.8 recommends 'Appendix').",
                     "Use \\section*{\\Large Appendix} and call it 'Appendix'.")

        # AP.2 appendix references exist
        app_pos = body.find("\\appendix")
        app_sections = []
        if app_pos >= 0:
            seg = body[app_pos:]
            for m in re.finditer(r"\\section\*?\{", seg):
                pass
            app_sections = [m.group(1) for m in re.finditer(r"\\section\*?\{([^{}]*)\}", seg)]
        letters = [chr(ord("A") + i) for i in range(len(app_sections))]
        for m in re.finditer(r"Appendix(?:\s|~)+([A-Z])\b", body):
            if m.group(1) not in letters:
                ln = body[:m.start()].count("\n") + 1
                self.add("AP.2", "WARN", path, ln, body.splitlines()[ln - 1],
                         f"Text refers to 'Appendix {m.group(1)}' but detected appendix sections are {letters or 'none'} (AP.2).",
                         "Verify the referenced appendix exists and update numbering/references.")

        # P.2 multiple tex files
        if len(self.tex_files) > 1:
            self.add("P.2", "INFO", path, 0, ", ".join(os.path.basename(p) for p in self.tex_files),
                     f"{len(self.tex_files)} .tex files found (P.2 recommends a single main.tex).",
                     "Consider consolidating into main.tex unless multi-file is required.")

        # C.5 / C.8 citations
        self.mark("C.5")
        self.mark("C.8")
        verb = r"(?:show|shows|showed|demonstrate|demonstrates|demonstrated|propose|proposes|proposed|introduce|introduces|introduced|find|finds|found|report|reports|reported|observe|observes|observed|argue|argues|argued|use|uses|used|is|are|was|were|suggest|suggests|suggested|present|presents|presented|study|studies|studied)"
        for m in re.finditer(r"\\citep\{[^}]+\}\s+" + verb + r"\b", body):
            ln = body[:m.start()].count("\n") + 1
            self.add("C.5", "WARN", path, ln, body.splitlines()[ln - 1],
                     "\\citep appears to be part of the sentence (followed by a verb) — likely should be \\citet (C.5).",
                     "Use \\citet when the citation is the sentence subject.")
        for m in re.finditer(r"(?:^|[.!?]\s+)\\citep\{[^}]+\}", body):
            ln = body[:m.start()].count("\n") + 1
            self.add("C.5", "WARN", path, ln, body.splitlines()[ln - 1],
                     "Sentence starts with \\citep — if it is the subject, use \\citet (C.5).",
                     "Use \\citet for sentence-subject citations.")
        for m in re.finditer(r"[A-Za-z0-9)]\\cite[a-zA-Z]*\{", body):
            ln = body[:m.start()].count("\n") + 1
            self.add("C.8", "WARN", path, ln, body.splitlines()[ln - 1],
                     "Missing space before citation command (C.8).", "Insert a space before \\cite...")

        # Figure / table checks
        self._check_floats(path, raw, body)
        self._check_captionsetup(path, body)
        self._check_citecolor(path, body)

    def _check_floats(self, path, raw, body):
        for r in ["FIG.Export.1", "FIG.Table.1", "FIG.Caption.1", "FIG.Caption.3", "FIG.Layout.4"]:
            self.mark(r)
        labels = {}
        for m in re.finditer(r"\\label\{([^}]+)\}", body):
            labels[m.group(1)] = body[:m.start()].count("\n") + 1

        refs = set()
        for m in re.finditer(r"\\(?:ref|autoref|cref|Cref|pageref|eqref)\{([^}]+)\}", body):
            for k in m.group(1).split(","):
                refs.add(k.strip())

        for env in ("figure", "figure*", "table", "table*"):
            for m in re.finditer(r"\\begin\{" + re.escape(env) + r"\}(.*?)\\end\{" + re.escape(env) + r"\}", body, re.S):
                content = m.group(1)
                start_line = body[:m.start()].count("\n") + 1
                env_name = env.rstrip("*")
                # label
                lm = re.search(r"\\label\{([^}]+)\}", content)
                label = lm.group(1) if lm else None
                if label is None:
                    self.add("FIG.Layout.4", "WARN", path, start_line, content[:90],
                             f"{env_name} environment has no \\label (cannot be referenced/checked).", "Add a \\label and reference it in text.")
                elif label not in refs:
                    self.add("FIG.Layout.4", "WARN", path, start_line, content[:90],
                             f"{env_name} '{label}' is never referenced in the text (FIG.Layout.4: every float must be referenced).",
                             f"Add \\ref{{{label}}} in the text or remove the float.")
                # caption
                cm = re.search(r"\\caption(?:\[[^\]]*\])?\{", content)
                if not cm:
                    self.add("FIG.Caption.1", "FAIL", path, start_line, content[:90],
                             f"{env_name} has no \\caption (FIG.Caption.1).", "Add a detailed, self-contained caption.")
                # includegraphics vector
                for gm in re.finditer(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", content):
                    gpath = gm.group(1).strip()
                    ext = os.path.splitext(gpath)[1].lower()
                    if ext in (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tif", ".tiff"):
                        self.add("FIG.Export.1", "FAIL", path, start_line, gm.group(0),
                                 f"Raster figure '{gpath}' ({ext}) included (FIG.Export.1: export plots/diagrams as vector PDF).",
                                 "Re-export as PDF (vector) and update \\includegraphics path; verify at 100% zoom.")
                # caption position - figure: caption before graphics means above
                if env_name == "figure" and cm:
                    gm = re.search(r"\\includegraphics", content)
                    if gm and cm.start() < gm.start():
                        self.add("FIG.Caption.3", "WARN", path, start_line, content[:90],
                                 "Figure caption appears before the image (caption above). Guide default is below; obey venue if it requires above.",
                                 "Move \\caption{...} after \\includegraphics (unless venue requires above).")
                if env_name == "table":
                    tm = re.search(r"\\begin\{tabular", content)
                    if tm:
                        # tabular column spec may be wrapped
                        spec = content[tm.end():tm.end() + 120]
                        spec = spec[spec.find("{") + 1: spec.find("}", spec.find("{"))] if "{" in spec else ""
                        if "|" in spec:
                            self.add("FIG.Table.1", "FAIL", path, start_line, "\\begin{tabular}" + spec,
                                     "Table uses vertical lines '|' in column spec (FIG.Table.1: remove all vertical rules).",
                                     "Remove '|' and use booktabs/\\shline-style horizontal rules.")
                    if cm and tm and cm.start() < tm.start():
                        self.add("FIG.Caption.3", "WARN", path, start_line, content[:90],
                                 "Table caption appears above the tabular. Guide default is below; obey venue if it requires above.",
                                 "Move \\caption after tabular (unless venue requires table captions above).")
                    # bold overuse in table
                    nb = len(re.findall(r"\\textbf\{", content))
                    ncols = 1
                    if tm:
                        spec2 = content[tm.end():tm.end() + 120]
                        if "{" in spec2:
                            inner = spec2[spec2.find("{") + 1: spec2.find("}", spec2.find("{"))]
                            ncols = max(1, len(re.findall(r"[lcrpXxvm]", re.sub(r"p\{[^}]*\}|>\{[^}]*\}|<\{[^}]*\}", "", inner))))
                    if nb > max(1, ncols):
                        self.add("FIG.Table.4", "INFO", path, start_line, content[:90],
                                 f"{nb} bold cells in a table with ~{ncols} columns — check that only the best result per column is bold (FIG.Table.4).",
                                 "Bold only the best value in each column; do not bold headers/rows.")

        # referenced figure/table labels that do not exist
        for r in refs:
            if re.match(r"(fig|tab):", r) and r not in labels:
                self.add("FIG.Layout.4", "FAIL", path, 0, f"\\ref{{{r}}}",
                         f"Reference to missing float label '{r}'.", "Fix the label or remove the reference.")

    def _check_captionsetup(self, path, body):
        self.mark("FIG.Caption.4")
        if "\\begin{figure" in body or "\\begin{table" in body:
            if not re.search(r"\\captionsetup\{[^}]*(font\s*=\s*(footnotesize|small))", body):
                self.add("FIG.Caption.4", "WARN", path, 0, "\\captionsetup",
                         "No \\captionsetup{font=footnotesize/small} found (FIG.Caption.4: captions should be visually distinct).",
                         "Add \\captionsetup{font=footnotesize} (or at least font=small).")

    def _check_citecolor(self, path, body):
        self.mark("C.10")
        if "hyperref" in body or "\\begin{document}" in body:
            if "colorlinks" in body and not re.search(r"citecolor", body):
                self.add("C.10", "INFO", path, 0, "hyperref", "colorlinks used without explicit citecolor (C.10 recommends a soft color such as #0071BC).",
                         "Set a soft citecolor, e.g. \\definecolor{citecolor}{HTML}{0071BC}.")

    # ---------- bib checks ----------
    def check_bib(self):
        if not self.bib_files:
            return
        rules = ["C.2", "C.3", "C.6", "C.7", "C.9"]
        for r in rules:
            self.mark(r)
        entries = []
        for path in self.bib_files:
            text = read_text(path)
            for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", text):
                kind, key = m.group(1).lower(), m.group(2)
                start = m.start()
                # find the entry's opening brace and its matching closing brace
                open_idx = text.find("{", m.start(), m.end())
                depth, i = 0, open_idx
                while i < len(text):
                    if text[i] == "{":
                        depth += 1
                    elif text[i] == "}":
                        depth -= 1
                        if depth == 0:
                            break
                    i += 1
                body = text[open_idx + 1:i]
                fields = {}
                for fm in re.finditer(r"(\w+)\s*=\s*(\{|(\"[^\"]*\")|[^,\n]+)", body):
                    fname = fm.group(1).lower()
                    val = fm.group(2)
                    if val.startswith("{"):
                        # grab balanced braces
                        j, d = fm.start(2), 0
                        while j < len(body):
                            if body[j] == "{":
                                d += 1
                            elif body[j] == "}":
                                d -= 1
                                if d == 0:
                                    break
                            j += 1
                        val = body[fm.start(2) + 1:j]
                    else:
                        val = val.strip().strip('"')
                    fields[fname] = re.sub(r"\s+", " ", val).strip()
                line = text[:start].count("\n") + 1
                entries.append((path, line, kind, key, fields, text[start:i + 1]))

        # duplicate keys & titles
        seen_keys = {}
        seen_titles = {}
        for path, line, kind, key, fields, raw in entries:
            if key in seen_keys:
                self.add("C.7", "FAIL", path, line, raw[:90], f"Duplicate bib key '{key}' (C.7).", "Merge/remove the duplicate entry.")
            seen_keys[key] = line
            title = re.sub(r"[^a-z0-9]", "", fields.get("title", "").lower())
            if title:
                if title in seen_titles:
                    self.add("C.7", "WARN", path, line, fields.get("title", "")[:90],
                             f"Duplicate title also seen at {seen_titles[title]} (different key) (C.7).",
                             "Remove the duplicate entry and update citations.")
                seen_titles[title] = f"{os.path.basename(path)}:{line}"

            # required fields
            missing = [f for f in ("title", "author", "year") if not fields.get(f)]
            if kind in ("inproceedings", "conference") and not (fields.get("booktitle") or fields.get("journal")):
                missing.append("booktitle")
            if kind == "article" and not (fields.get("journal") or fields.get("booktitle")):
                missing.append("journal")
            if missing:
                self.add("C.2", "FAIL", path, line, raw[:90],
                         f"Bib entry '{key}' missing required field(s): {', '.join(missing)} (C.2/C.6).",
                         "Complete the entry from an authoritative source (publisher page / Google Scholar), then verify.")

            # pages / volume removal
            if fields.get("pages") or fields.get("volume"):
                self.add("C.6", "WARN", path, line, raw[:90],
                         f"Entry '{key}' has pages/volume field (C.6: delete page/volume for clean formatting).",
                         "Remove pages/volume per guide (unless venue style requires them).")

            # conference venue abbreviated
            if kind == "inproceedings":
                bt = fields.get("booktitle", "")
                if re.search(r"Proceedings of|Conference on|International Conference|Advances in Neural", bt, re.I) and len(bt) > 12:
                    self.add("C.6", "WARN", path, line, raw[:90],
                             f"Entry '{key}' booktitle looks like a full conference name '{bt[:60]}' (C.6: use 4-letter abbreviation like CVPR/ICML).",
                             "Shorten booktitle to the standard abbreviation (verify venue style).")
                if re.search(r"arxiv", bt, re.I):
                    self.add("C.6", "INFO", path, line, raw[:90],
                             f"Entry '{key}' is @inproceedings with arXiv in booktitle — check entry type (arXiv -> @article) (C.6).",
                             "Use @article for arXiv preprints; prefer published version if one exists.")

            # arXiv journal entry -> verify publication status
            j = fields.get("journal", "") + " " + fields.get("booktitle", "")
            if re.search(r"arxiv", j, re.I):
                self.add("C.2", "INFO", path, line, raw[:90],
                         f"Entry '{key}' appears to be an arXiv version — verify via web search whether a published version exists (C.2/PC Phase 5).",
                         "Search for a peer-reviewed version; if found, update the bib entry to the published venue.")

            # year sanity
            yr = fields.get("year", "")
            if yr and not re.fullmatch(r"(19|20)\d{2}", yr):
                self.add("C.6", "WARN", path, line, raw[:90], f"Entry '{key}' has unusual year '{yr}'.", "Check and correct the year.")

        if entries:
            if len(entries) < 30:
                self.add("C.3", "INFO", self.bib_files[0], 0, f"{len(entries)} bib entries",
                         f"Only {len(entries)} references (C.3 reference point: most papers in mainstream areas have 60+, often 90+; not a hard rule).",
                         "Check whether important related work is missing; do not pad with irrelevant citations.")
            else:
                self.add("C.3", "INFO", self.bib_files[0], 0, f"{len(entries)} bib entries",
                         f"{len(entries)} bib entries — reference count is in a healthy range (C.3).", "No action needed.")

            # C.9 multi-cite chronological order
            years = {e[3]: e[4].get("year", "") for e in entries}
            for path, kind, text in self.text_files:
                if kind != "tex":
                    continue
                body = strip_tex_comments(text)
                for m in re.finditer(r"\\cite[pt]?\{([^}]+)\}", body):
                    keys = [k.strip() for k in m.group(1).split(",")]
                    if len(keys) < 2:
                        continue
                    ys = []
                    for k in keys:
                        y = years.get(k, "")
                        ys.append((y, k))
                    known = [(y, k) for y, k in ys if re.fullmatch(r"(19|20)\d{2}", y)]
                    if len(known) == len(keys):
                        order = [k for y, k in sorted(known, key=lambda x: x[0])]
                        if order != keys:
                            ln = body[:m.start()].count("\n") + 1
                            self.add("C.9", "WARN", path, ln, body.splitlines()[ln - 1],
                                     f"Multi-key citation '{m.group(1)}' is not in chronological order (C.9).",
                                     "Order citations by year (e.g., '\\citep{a2023,b2025}').")

    # ---------- report ----------
    def run(self):
        self.collect()
        self.check_text()
        self.check_bib()
        return self.report()

    def report(self):
        counts = {"FAIL": 0, "WARN": 0, "INFO": 0}
        for f in self.findings:
            counts[f.severity] += 1
        findings = sorted(self.findings, key=lambda f: (SEV_ORDER[f.severity], f.rule, f.file, f.line))
        rules_with_issue = {f.rule for f in findings if f.severity in ("FAIL", "WARN")}
        passed = [r for r in self.executed if r not in rules_with_issue]

        out = []
        out.append("# Phase 2 — Automated Static Checks\n")
        out.append(f"- Date: {date.today().isoformat()}")
        out.append(f"- Root scanned: `{self.base}`")
        out.append(f"- TeX files: {[self.rel(p) for p in self.tex_files] or 'none'}")
        out.append(f"- Bib files: {[self.rel(p) for p in self.bib_files] or 'none'}")
        out.append(f"- Text sources: {len(self.text_files)}")
        out.append(f"- **Summary**: 🔴 FAIL: {counts['FAIL']} | 🟡 WARN: {counts['WARN']} | 🔵 INFO: {counts['INFO']} | rules checked without FAIL/WARN: {len(passed)}")
        out.append("\n> Preliminary machine checks only (heuristics). Agents must re-verify every item and check all rules not covered here; no finding does NOT mean PASS.\n")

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
        out.append("\n## Rules NOT Covered by This Script (must be checked by Agents A–D)\n")
        out.append("All semantic/visual rules: G.1–G.5, S.2–S.6, S.8–S.9, S.11, L.1–L.2, L.6, F.1, F.4–F.5, LA.1–LA.4, C.1, C.4, all FIG.Font/Content/Diagram/Plot/Layout/Rhythm/Tool rules, AP.1, AP.3–AP.7, all PC Phase 3–5 duties.\n")
        return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Static preliminary checks for academic-paper-review skill")
    ap.add_argument("path", help="Paper directory or single file")
    ap.add_argument("--out", default=None, help="Write markdown report to this path")
    args = ap.parse_args()
    if not os.path.exists(args.path):
        print(f"Error: path not found: {args.path}", file=sys.stderr)
        return 1
    report = Checker(args.path).run()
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
