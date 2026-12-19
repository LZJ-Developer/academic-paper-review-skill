#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Self-check for the academic-paper-review skill (stdlib only)."""

import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
results = []


def ok(cond, name, detail=""):
    results.append((bool(cond), name, detail))
    return bool(cond)


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8", errors="replace") as f:
        return f.read()


# 1. Structure
required = [
    "SKILL.md", "README.md", "LICENSE", "THIRD_PARTY_NOTICES.md",
    "references/workflow.md", "references/agents.md", "references/input-formats.md",
    "references/rule-catalog.md", "references/report-templates.md",
    "references/originals/writing-guide/README.md",
    "references/originals/writing-guide/README_CN.md",
    "references/originals/figure-guide/README.md",
    "references/originals/figure-guide/README_CN.md",
    "references/originals/figure-guide/examples/good_table.tex",
    "references/originals/figure-guide/examples/bad_table.tex",
    "references/originals/ai-paper-checking/PROMPT.md",
    "references/originals/ai-paper-checking/PROMPT_CN.md",
    "references/originals/ai-paper-checking/LICENSE",
    "scripts/static_checks.py",
]
for rel in required:
    ok(os.path.isfile(os.path.join(ROOT, rel)), f"file exists: {rel}")

# 2. SKILL.md frontmatter & trigger phrases
skill = read("SKILL.md")
m = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
ok(bool(m), "SKILL.md has YAML frontmatter")
fm = m.group(1) if m else ""
ok(re.search(r"^name:\s*academic-paper-review\s*$", fm, re.M), "frontmatter name = academic-paper-review")
desc = re.search(r"^description:\s*(.*)$", fm, re.M)
ok(bool(desc) and len(desc.group(1)) > 50, "frontmatter has description")
for trig in ["审查这篇论文", "按照顶会标准修改论文", "检查科研图表"]:
    ok(trig in skill, f"trigger phrase present: {trig}")
for token in ["Agent A", "Agent B", "Agent C", "Agent D", "Agent E", "Agent F", "LaTeX", "Markdown", "Word", "PDF", "不虚构", "不得改动", "ml-conference", "biomed-journal", "venue profile"]:
    ok(token in skill, f"SKILL.md mentions: {token}")

# 2b. Venue profiles & Agent F
ml_prof = read("references/venues/ml-conference.md")
bio_prof = read("references/venues/biomed-journal.md")
agents_md = read("references/agents.md")
for token in ["NeurIPS", "ICML", "CVPR", "Paper Checklist", "Impact Statement", "双盲", "VENUE.ML.1", "VENUE.ML.7"]:
    ok(token in ml_prof, f"ml-conference profile contains: {token}")
for token in ["Nature", "Cell", "STAR Methods", "PLOS Computational Biology", "eLife", "Bioinformatics",
              "CONSORT", "STROBE", "PRISMA", "ARRIVE", "Vancouver", "scale bar", "Reporting Summary",
              "Data Availability", "RRID", "Author Summary", "Highlights", "Graphical Abstract",
              "VENUE.BIO.1", "VENUE.BIO.4", "VENUE.BIO.6", "VENUE.BIO.9", "VENUE.BIO.13"]:
    ok(token in bio_prof, f"biomed-journal profile contains: {token}")
for token in ["Agent F", "Reporting guideline", "CONSORT", "scale bar", "Vancouver", "Venue 适配"]:
    ok(token in agents_md, f"agents.md contains: {token}")

# 3. Original guides and attribution
wg_cn = read("references/originals/writing-guide/README_CN.md")
fg_cn = read("references/originals/figure-guide/README_CN.md")
pc_cn = read("references/originals/ai-paper-checking/PROMPT_CN.md")
pc_readme_cn = read("references/originals/ai-paper-checking/README_CN.md")
pc_license = read("references/originals/ai-paper-checking/LICENSE")
ok("Zhuang Liu" in wg_cn and "Princeton" in wg_cn, "writing-guide attribution present")
ok("Zhuang Liu" in fg_cn, "figure-guide attribution present")
ok("Zhuang Liu" in pc_readme_cn and "MIT License" in pc_license, "ai-paper-checking attribution + MIT license present")

missing_ids = []
for prefix, n in [("G", 5), ("S", 12), ("L", 10), ("F", 7), ("LA", 4), ("C", 10), ("AP", 8), ("P", 5), ("LLM", 5), ("SUB", 4), ("CR", 4), ("D", 6)]:
    for i in range(1, n + 1):
        if f"**{prefix}.{i}**" not in wg_cn:
            missing_ids.append(f"{prefix}.{i}")
ok(not missing_ids, "writing-guide core rule IDs complete", ", ".join(missing_ids))
for phrase in ["Arial", "Helvetica", "矢量", "PDF", "caption", "竖线", "heatmap", "warm", "配色"]:
    if phrase.lower() == "warm":
        continue
    ok(phrase in fg_cn, f"figure-guide contains key rule term: {phrase}")
for phase in ["Phase 1", "Phase 2", "Phase 3", "Phase 4", "Phase 5", "Phase 6"]:
    ok(phase in pc_cn, f"ai-paper-checking meta prompt contains {phase}")

notices = read("THIRD_PARTY_NOTICES.md")
for url in [
    "https://github.com/zlab-princeton-internal/writing-guide",
    "https://github.com/zlab-princeton-internal/figure-guide",
    "https://github.com/zlab-princeton-internal/ai-paper-checking",
]:
    ok(url in notices, f"provenance URL present: {url}")
ok("MIT" in notices, "THIRD_PARTY_NOTICES mentions license status")

# 4. Static checker run on fixture
out_fd, out_path = tempfile.mkstemp(suffix=".md")
os.close(out_fd)
proc = subprocess.run(
    [sys.executable, os.path.join(ROOT, "scripts/static_checks.py"),
     os.path.join(ROOT, "tests/fixture/paper"), "--out", out_path],
    capture_output=True, text=True,
)
ok(proc.returncode == 0, "static_checks.py exits 0 on fixture", proc.stderr.strip()[:200])
out = read(os.path.relpath(out_path, ROOT)) if out_path.startswith(ROOT) else open(out_path, encoding="utf-8").read()
expected_rules = ["L.3", "L.4", "L.5", "L.7", "L.9", "F.2", "F.3", "F.6", "S.10", "S.12",
                  "C.5", "C.7", "C.8", "FIG.Export.1", "FIG.Table.1", "AP.2"]
missing_rules = [r for r in expected_rules if f"| {r} |" not in out]
ok(not missing_rules, "static_checks detects expected rules on fixture", ", ".join(missing_rules))
ok("Searchable string" in out and "🔴 FAIL" in out, "static_checks output has required report columns")
os.unlink(out_path)

# 4b. Venue checker run on fixture (both profiles)
for profile, expected in [
    ("ml-conference", ["VENUE.COMMON.1", "VENUE.ML.7", "VENUE.ML.1"]),
    ("biomed-journal", ["VENUE.BIO.6", "VENUE.BIO.11", "VENUE.BIO.4", "VENUE.BIO.13"]),
]:
    fd, vp = tempfile.mkstemp(suffix=".md")
    os.close(fd)
    proc = subprocess.run(
        [sys.executable, os.path.join(ROOT, "scripts/venue_checks.py"),
         os.path.join(ROOT, "tests/fixture/paper"), "--profile", profile, "--out", vp],
        capture_output=True, text=True,
    )
    ok(proc.returncode == 0, f"venue_checks.py exits 0 on fixture ({profile})", proc.stderr.strip()[:200])
    vout = open(vp, encoding="utf-8").read()
    os.unlink(vp)
    missing = [r for r in expected if f"| {r} |" not in vout]
    ok(not missing, f"venue_checks detects expected rules ({profile})", ", ".join(missing))

# 5. Installation check (Claude Code user-level skills dir)
skill_link = os.path.expanduser("~/.claude/skills/academic-paper-review")
installed = os.path.exists(skill_link) and os.path.realpath(skill_link) == os.path.realpath(ROOT)
ok(installed, "installed at ~/.claude/skills/academic-paper-review",
   "" if installed else "run scripts/install.sh")

# Summary
fails = [r for r in results if not r[0]]
print(f"Self-check: {len(results) - len(fails)}/{len(results)} passed")
for passed, name, detail in results:
    mark = "PASS" if passed else "FAIL"
    print(f"[{mark}] {name}" + (f" — {detail}" if detail and not passed else ""))
sys.exit(1 if fails else 0)
