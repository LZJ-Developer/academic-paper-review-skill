# Third-Party Notices & Provenance

This skill integrates and references guidelines authored by **Zhuang Liu Lab @ Princeton University** (By [Zhuang Liu](https://liuzhuang13.github.io/)). The original files are preserved unmodified under `references/originals/` for attribution and traceability.

## Upstream repositories

| Local directory | Upstream | Commit (as fetched 2026-12-19) | Author | License status |
|---|---|---|---|---|
| `references/originals/writing-guide/` | https://github.com/zlab-princeton-internal/writing-guide | `7cfe4f7c2d270ab510f0c5da481ca280f9cfa880` | Zhuang Liu (Zhuang Liu Lab @ Princeton University) | No standalone LICENSE file in upstream; README states "本指南最初是写给我们组内成员的。欢迎其他人参考或改编使用。" / "Others are welcome to adopt or adapt it for their own use." |
| `references/originals/figure-guide/` | https://github.com/zlab-princeton-internal/figure-guide | `db4d3e2fd990c139c4b9ab495e4a4ef67e7544e5` | Zhuang Liu (Zhuang Liu Lab @ Princeton University) | No standalone LICENSE file in upstream; README states it is welcome to be referenced or adapted. Example images belong to their respective cited papers. |
| `references/originals/ai-paper-checking/` | https://github.com/zlab-princeton-internal/ai-paper-checking | `df002c96aae0060fd5bcb0fdebb8c1e746394270` | Zhuang Liu (Zhuang Liu Lab @ Princeton University) | MIT License, Copyright (c) 2025 Zhuang Liu (copied verbatim at `references/originals/ai-paper-checking/LICENSE`) |

The original writing-guide and figure-guide READMEs also credit ideas from Simon Peyton Jones, Bill Freeman, Jitendra Malik, Jia-Bin Huang, and Andrej Karpathy; see the Acknowledgements section of `references/originals/writing-guide/README_CN.md`.

## What this repository adds

- `SKILL.md`, `references/workflow.md`, `references/agents.md`, `references/input-formats.md`, `references/rule-catalog.md`, `references/report-templates.md`
- `scripts/static_checks.py`, `scripts/self_check.py`, `scripts/install.sh`
- `tests/fixture/` (synthetic test paper; not a real publication)

These additions are released under the MIT License in this repository's `LICENSE` (Copyright (c) 2026 LZJ-Developer). The original upstream materials remain the property of their respective authors under their own terms; nothing in this repository's MIT license overrides those terms.

## Usage note

If you redistribute this repository publicly, keep `references/originals/` attribution intact, retain `references/originals/ai-paper-checking/LICENSE`, and link back to the three upstream repositories. If an upstream author asks for removal or adjustment of republished original text/examples, follow their request.
