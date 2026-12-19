# academic-paper-review

学术论文全流程审查 Skill（Claude Code / Agent Skills 格式）。整合普林斯顿大学 Zhuang Liu Lab 的三份公开指南：

- [writing-guide](https://github.com/zlab-princeton-internal/writing-guide) — 学术论文写作指南
- [figure-guide](https://github.com/zlab-princeton-internal/figure-guide) — 科研图表与排版指南
- [ai-paper-checking](https://github.com/zlab-princeton-internal/ai-paper-checking) — AI 论文检查 Meta Prompt

原始指南中英文全文与示例原样保存在 `references/originals/`，署名与来源见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 功能

- 支持 LaTeX、Markdown、Word（.docx）、PDF，以及混合输入
- **Venue profile 驱动**：先选 `ml-conference`（NeurIPS/ICML/CVPR 等）或 `biomed-journal`（Nature/Nature Methods/NMI/Cell/PLOS Comp Biol/eLife/Bioinformatics/医学期刊；MICCAI/ISMB/RECOMB），再按 `目标 venue 规范 > 原始指南 > 通用实践` 执行；与指南冲突的条目记入 Venue override table，不误报
- 多 Agent 并行分审，再由汇总 Agent 仲裁冲突、生成修改路线图：
  - **Agent A**：科研故事、创新性及论证逻辑（逐 Section Weaknesses/Strengths + claim–evidence 对齐；teaser/贡献列表 vs IMRAD/Results-first）
  - **Agent B**：学术语言、章节结构、术语与格式一致性、摘要/Author Summary/Highlights、字数与 Methods 位置
  - **Agent C**：科研图表、字体、图注及排版（读原始图 + 编译 PDF 每页；生物医学模式检查多面板、scale bar、统计标注、Graphical Abstract）
  - **Agent D**：参考文献、引用真实性及格式（WebSearch 逐条核实 + 验证 URL；ML 作者-年份 vs 生物医学 Vancouver/SCIMED）
  - **Agent F（生物医学模式条件启用）**：统计报告（n、重复、随机化/盲法、检验、精确 P 值、效应量/CI）、reporting guideline（CONSORT/STROBE/PRISMA/ARRIVE/STARD/TRIPOD/COREQ）、Data/Code Availability、伦理审批与知情同意、临床试验注册、Key Resources Table/RRID、Author Contributions、Competing Interests、Funding、Reporting Summary
  - **Agent E**：汇总审查意见、识别冲突并制定修改方案
- Python 静态初筛脚本 `scripts/static_checks.py`（零第三方依赖）
- 中英文双语审查报告（`PAPER_REVIEW_REPORT.md` / `PAPER_REVIEW_REPORT_CN.md`），每个问题含位置（可 Ctrl+F 原文）、严重程度、优先级、证据、修改建议、规则来源
- 硬约束：不虚构文献/实验/统计；未经确认不修改原稿；只写入 `paper_review_output/`

## 目录结构

```text
academic-paper-review-skill/
├── SKILL.md                        # 技能入口（触发词、硬约束、工作流路由）
├── README.md
├── LICENSE                         # MIT (本仓库新增部分)
├── THIRD_PARTY_NOTICES.md          # 上游来源、提交哈希与许可状态
├── references/
│   ├── workflow.md                 # Phase 0–6 完整流程与产物约定
│   ├── agents.md                   # Agent A–E 检查清单与输出契约
│   ├── input-formats.md            # LaTeX / Markdown / Word / PDF 读取与降级
│   ├── rule-catalog.md             # 规则编号总表（WG / FG / PC）与负责 Agent
│   ├── report-templates.md         # 中英文报告模板（含生物医学统计/声明章节）
│   ├── venues/                     # Venue profile 层
│   │   ├── README.md               # 选择流程、优先级与覆盖规则
│   │   ├── ml-conference.md        # NeurIPS/ICML/CVPR 等顶会规范与 VENUE.ML.*
│   │   └── biomed-journal.md       # 生物医学期刊/会议规范与 VENUE.BIO.*
│   └── originals/                  # 三份原始指南全文 + 示例 + LICENSE（未改动）
├── scripts/
│   ├── static_checks.py            # 通用指南程序化初筛脚本
│   ├── venue_checks.py             # venue 层静态初筛（摘要/字数/声明/统计关键词/引用样式等）
│   ├── self_check.py               # 安装与完整性自检
│   └── install.sh                  # 链接到 ~/.claude/skills/academic-paper-review
└── tests/fixture/paper/            # 含故意违规项的合成测试论文
```

## 安装

```bash
git clone <your-repo-url> ~/project/academic-paper-review-skill
bash ~/project/academic-paper-review-skill/scripts/install.sh
python3 ~/project/academic-paper-review-skill/scripts/self_check.py
```

`install.sh` 默认在 `~/.claude/skills/academic-paper-review` 创建指向本仓库的符号链接（`--copy` 改为复制）。Claude Code 会在新会话自动发现该 Skill；Codex 等其他宿主可将目录链接到 `<project>/.agents/skills/academic-paper-review` 或 `~/.codex/skills/academic-paper-review`。

## 调用示例

在 Claude Code 中直接说：

```text
审查这篇论文：/path/to/paper/main.tex，目标会议 NeurIPS 2026
```

```text
按照顶会标准修改论文，先给审查报告和修改方案，不要直接改原稿
```

```text
审查这篇论文：/path/to/paper/main.tex，目标期刊 Nature Methods（生物医学期刊模式）
```

```text
检查这篇论文的生物医学期刊合规项：统计报告、数据/代码可用性、伦理声明、reporting guideline
```

```text
检查科研图表：/path/to/paper（同时看原始图片和编译后的 PDF）
```

触发词包括：“审查这篇论文”“按照顶会标准修改论文”“检查科研图表”“投稿前检查论文”“检查参考文献”“review this paper”“check my figures”等。

审查产物写入论文目录下 `paper_review_output/`：

```text
phase0_scope.md / phase1_inputs.md / phase2_results.md / phase2_venue_results.md
phaseA_results.md ... phaseE_results.md (+ phaseF_results.md in biomedical mode)
PAPER_REVIEW_REPORT.md / PAPER_REVIEW_REPORT_CN.md（可选 PDF）
```

## 单独运行静态检查

```bash
python3 scripts/static_checks.py <论文目录或文件> --out paper_review_output/phase2_results.md
python3 scripts/venue_checks.py <论文目录或文件> --profile biomed-journal --out paper_review_output/phase2_venue_results.md
# 或 --profile ml-conference
```

脚本仅使用 Python 标准库。`static_checks.py` 覆盖通用指南的词表、格式一致性、结构、bib 字段/重复、引用启发式、图表环境等；`venue_checks.py` 覆盖 venue 层摘要词数/结构化摘要、字数/display items、必需声明、统计报告关键词、reporting guideline、引用样式、匿名/checklist 等。结果为初筛，必须由 Agent 复核。

## 支持的 venue profile

| Profile | 覆盖 |
|---|---|
| `ml-conference` | NeurIPS、ICML、CVPR、ICLR、ECCV、AAAI 等 ML/CV 顶会（页数、双盲、摘要、checklist/impact statement、图表、引用格式、rebuttal/传播惯例） |
| `biomed-journal` | Nature、Nature Methods、Nature Machine Intelligence、Cell / Cell Press STAR Methods、PLOS Computational Biology、eLife、Bioinformatics、NEJM/Lancet/JAMA/BMJ；MICCAI、ISMB/ECCB、RECOMB（字数、摘要类型、IMRAD/Results-first/STAR Methods、统计报告、reporting guideline、数据/代码/伦理声明、多面板图/scale bar/Vancouver 引用等） |

详见 [references/venues/README.md](references/venues/README.md)。具体页数/字数/政策逐年变化，Phase 0 应以官方 CFP/Author Guide 复核并记录 URL 与日期。

## 已知限制

- 只有 PDF 时无法检查 `.bib` 字段、`\citet`/`\citep`、矢量导出等源文件层规则；报告会明确列出未检查项。
- 静态脚本是启发式初筛，存在误报/漏报；LLM 与视觉审查同样需要人工复核。
- 自动审查不会替作者补造实验、数据或文献；需要补证据的条目会标注“需作者提供”。

## 致谢与许可

原始指南由 Zhuang Liu Lab @ Princeton University（Zhuang Liu）编写，详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。本仓库新增部分采用 MIT License，见 [LICENSE](LICENSE)。
