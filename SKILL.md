---
name: academic-paper-review
description: 学术论文全流程审查 Skill。当用户说“审查这篇论文”“按照顶会标准修改论文”“检查科研图表”“投稿前检查论文”“检查参考文献”“paper review”“review this paper”“check my figures”“check this paper against the writing guide”时调用。整合普林斯顿 Zhuang Liu Lab 的写作指南、图表指南与 AI 论文检查流程，支持 LaTeX / Markdown / Word / PDF，内置 ML/CV 顶会与生物医学期刊两套 venue profile（先遵循目标期刊规范再套用原始指南），以多 Agent 并行分审（故事与论证、语言与结构、图表与排版、参考文献与引用，生物医学模式加统计与报告合规），最后由汇总 Agent 整合冲突并给出可执行修改方案。默认只读审查、产出中英文双语报告，不虚构文献/实验/统计，未经用户确认不修改原稿。
allowed-tools: Read Write Edit Bash WebSearch WebFetch
license: MIT
metadata:
  version: "1.0.0"
  skill-author: LZJ-Developer
  upstream: "Zhuang Liu Lab @ Princeton University (writing-guide, figure-guide, ai-paper-checking)"
---

# Academic Paper Review

把一篇学术论文当作一次投稿前的“多角色同行评审 + 格式合规审计”：**先定目标期刊规范，再按住两套原始指南逐条穷举检查，最后由一个总结 Agent 消解冲突、排出优先级、给出修改路线图。** 默认只读原稿，只写审查产物。

## 调用触发

满足以下任一情形即加载本 Skill：

- 用户说“审查这篇论文”“按照顶会标准修改论文”“检查科研图表”“检查参考文献/引用”“投稿前检查”。
- 用户给出论文路径（`.tex` / `.md` / `.docx` / `.pdf` 或含论文的目录）并请求 review、critique、proofread、format check、figure check。
- 用户要求对照普林斯顿 Zhuang Liu Lab 的 writing guide / figure guide / ai-paper-checking 检查论文。

不适用：只需翻译一段文字、只做单项润色且不涉及整体审查时，按普通任务处理，不必启动多 Agent 全流程。

## 不可违反的硬约束

1. **不虚构**：不得编造参考文献、实验结果、统计数据、页码、作者或 URL。引用验证必须 WebSearch 实查；查不到就标 `UNVERIFIED / WARN`，绝不补一个“看起来合理”的条目。
2. **不改原稿**：未经用户明确确认，不得改动论文源文件（`.tex` `.bib` `.docx` `.md` 等）及其中的任何文字、数字、图。所有结果写入独立的 `paper_review_output/`（见工作流）；用户确认后要改，也先备份或生成 patch/副本。
3. **期刊规范优先**：目标期刊/会议的作者指南 > 本 Skill 内置的原始指南 > 通用最佳实践。两者冲突时服从期刊规范，并在报告中记录“因期刊规范而豁免/调整”的条目。
4. **穷举检查，不抽样**：每条规则、每个段落、每张图/表、每条 bib 条目都查；列出全部 FAIL 与 WARN，不做“只报 Top 3”。
5. **每个问题必须可 Ctrl+F 定位**：给出原文可搜索字符串（不可只给行号）；行号/页码只作补充。
6. **已知局限要写明**：自动脚本与 LLM 审查均有误报/漏报，报告开头必须放“需人工复核”声明；缺少源文件（如只有 PDF）时明确列出无法检查的项。
7. **中间结果落盘**：每个阶段完成后立即写入文件，不要留到最后凭记忆汇总。

## 工作流总览

完整细则见 [references/workflow.md](references/workflow.md)，各 Agent 的检查清单与输出契约见 [references/agents.md](references/agents.md)。

| 阶段 | 执行者 | 做什么 | 产物（写入 `paper_review_output/`） |
|---|---|---|---|
| Phase 0 | 主 Agent | 识别输入格式；选定 venue profile（`references/venues/`）；读取/核对目标期刊或会议规范并建立优先级与覆盖表 | `phase0_scope.md` |
| Phase 1 | 主 Agent | 按格式读取论文（LaTeX/MD/Word/PDF），确认编译 PDF、源图、bib 齐全 | `phase1_inputs.md` |
| Phase 2 | 主 Agent + 脚本 | 运行 `scripts/static_checks.py`（通用指南初筛）与 `scripts/venue_checks.py`（venue 层初筛） | `phase2_results.md`、`phase2_venue_results.md` |
| Phase 3 | **Agent A–D 并行**（生物医学/实证类加 **Agent F**） | A 故事/创新/论证；B 语言/结构/术语/摘要；C 图表/字体/图注/排版；D 参考文献/引用真实性/格式；F 统计报告/声明合规/reporting guideline（生物医学模式） | `phaseA_results.md` … `phaseD_results.md`、`phaseF_results.md` |
| Phase 4 | **Agent E** | 汇总、去重、识别冲突、按优先级与严重度排修改方案 | `phaseE_results.md` |
| Phase 5 | 主 Agent | 生成英文报告 → 独立完整翻译为中文报告（可再导出 PDF） | `PAPER_REVIEW_REPORT.md`、`PAPER_REVIEW_REPORT_CN.md`（可选 `.pdf`） |
| Phase 6 | 主 Agent | 交付自检：报告完整、位置可搜索、无虚构、原稿未被改动 | 自检记录 / 回复摘要 |

### 多 Agent 分工（Phase 3/4）

使用宿主平台的并行子 Agent 能力（Claude Code 中为 Agent 工具）同时启动 A、B、C、D，再启动 E。每个子 Agent 先读取 `references/agents.md` 中自己的小节、对应原始指南与 Phase 1/2 产物，然后独立写自己的结果文件，最后向主 Agent 返回摘要。

- **Agent A（故事、创新性、论证逻辑）**：总体原则 G.1–G.5，结构 S.1–S.12，逐 Section 整体评审（Weaknesses/Strengths），claim–evidence 对齐，limitations/failure cases，related work 位置与长度，conclusion 是否超越 abstract。
- **Agent B（语言、章节结构、术语一致性）**：语言 L.1–L.10，格式 F.1–F.7，结构中的段落级规则，Appendix AP.1–AP.4，缩写/术语/时态/数字精度/拼写与 caption 语法全文一致。
- **Agent C（图表、字体、图注、排版）**：Figure & Table Guide 全部规则 + LA.1–LA.4 + AP.5–AP.8；必须读**原始图文件**与**编译后的 PDF 每一页**（含 appendix），检查字体、字号、矢量导出、表格样式、caption、留白、widow、图表引用与分布节奏。
- **Agent D（参考文献、引用真实性、格式）**：C.1–C.10 + 原 PROMPT Phase 5；对每条 bib 做 WebSearch 核实（存在性、标题/作者/年份、是否已正式发表、验证 URL），检查 `\citet`/`\citep`、格式、重复、时间顺序、引用密度。
- **Agent F（统计报告、声明与 reporting guideline 合规，条件启用）**：当 venue profile 为 `biomed-journal`，或论文含实证/临床/生物实验数据时启用。检查精确 n、重复类型、随机化/盲法、纳入排除、统计检验与多重比较、精确 P 值、效应量与置信区间、误差棒定义；核对 CONSORT/STROBE/PRISMA/ARRIVE/STARD/TRIPOD/COREQ 等 reporting guideline；检查 Data/Code Availability、伦理审批与知情同意、临床试验注册、Key Resources Table/RRID、Author Contributions、Competing Interests、Funding、Reporting Summary、Highlights/Graphical Abstract/Author Summary。**只指出缺失或矛盾，绝不代填数据/统计结果。**
- **Agent E（汇总与冲突仲裁）**：合并 A–D（及 F）与 Phase 2 发现，去重，识别冲突（如“删减以省版面”vs“核心贡献需更多细节”、期刊允许宽表格 vs 指南禁竖线、ML 指南的 Related Work/摘要规则 vs 生物医学 IMRAD/结构化摘要），按“目标 venue 规范 > 原始指南 > 通用实践”仲裁并标注；给出 P0/P1/P2 修改路线图与“必须修复 / 应当修复 / 可选优化”。

## 输入格式支持

详见 [references/input-formats.md](references/input-formats.md)。

- **LaTeX**：定位含 `\begin{document}` 的主 `.tex`，读全部 `.tex`/`.bib`；缺 PDF 时编译（`pdflatex`+`bibtex` 或 `latexmk`），解析 `\includegraphics` 路径读原图。
- **Markdown**：读 `.md` 全文与图片引用；文本类规则可查，版面类规则标为不可判或渲染后检查。
- **Word（.docx）**：优先 `officecli`/`python-docx`，无则用 Python 标准库解压读 `word/document.xml`；可转 PDF 后做视觉检查。
- **PDF**：用 Read 工具按页读（视觉+文本）；有 `pdftotext`/`pypdf` 时辅助提取。只有 PDF 时明确声明无法检查源文件层规则（如 `\citet`、bib 字段、矢量导出）。

## 期刊/会议规范优先（Venue Profile）

本 Skill 内置两套 venue profile，Phase 0 必须选定其一并写入 `phase0_scope.md`：

| Profile | 适用 | 文件 |
|---|---|---|
| `ml-conference` | NeurIPS / ICML / CVPR / ICLR / ECCV / AAAI 等 ML/CV 顶会 | [references/venues/ml-conference.md](references/venues/ml-conference.md) |
| `biomed-journal` | Nature / Nature Methods / Nature Machine Intelligence / Cell / PLOS Computational Biology / eLife / Bioinformatics / 医学期刊；MICCAI / ISMB / RECOMB | [references/venues/biomed-journal.md](references/venues/biomed-journal.md) |

选择流程（详见 [references/venues/README.md](references/venues/README.md)）：

1. 用户明确指定的 venue → 直接采用对应 profile 与专属条目。
2. 未指定 → 从论文模板（`\documentclass`、`.sty`、Word 模板、页数/字数、摘要形式、参考文献样式）推断；无法可靠推断时询问用户一次；仍不指定则默认 `ml-conference` 并在报告中注明假设。
3. 有网络时 WebFetch 当年官方 Author Guide/CFP 复核数字与政策，记录来源 URL 与核对日期；无网络时使用 profile 基线并标注“未联网复核”。
4. 在 `phase0_scope.md` 写出 **Venue override table**：哪些原始指南规则适用、哪些被 venue 覆盖/豁免（例如 ML 的 Related Work 位置、摘要行数、`\citet`/`\citep` 在生物医学期刊不适用；生物医学的 Methods 位置、结构化摘要、Vancouver 引用在 ML 顶会不适用）。
5. 所有阶段按 `目标 venue 规范 > 原始指南 > 通用实践` 执行；被 venue 覆盖的条目不得报 FAIL，而是记录为“按 venue 豁免”。

## 原始指南与出处

原始指南全文（中英文）、检查 Meta Prompt、示例与许可证**原样保存**在 `references/originals/`，不得删改：

| 目录 | 内容 | 作者与来源 |
|---|---|---|
| `references/originals/writing-guide/` | `README.md`、`README_CN.md`（G/S/L/F/LA/C/AP/P/LLM/SUB/CR/D 规则） | Zhuang Liu Lab @ Princeton University，By [Zhuang Liu](https://liuzhuang13.github.io/)，上行 `https://github.com/zlab-princeton-internal/writing-guide` |
| `references/originals/figure-guide/` | `README.md`、`README_CN.md`、`examples/` | 同上，`https://github.com/zlab-princeton-internal/figure-guide` |
| `references/originals/ai-paper-checking/` | `PROMPT.md`、`PROMPT_CN.md`、`README*.md`、`LICENSE`（MIT, Copyright 2025 Zhuang Liu） | 同上，`https://github.com/zlab-princeton-internal/ai-paper-checking` |

本 Skill 的规则编号索引见 [references/rule-catalog.md](references/rule-catalog.md)，修改与再分发条款见仓库根目录 `THIRD_PARTY_NOTICES.md`。

## 报告要求

模板见 [references/report-templates.md](references/report-templates.md)。

- 输出**两个独立文件**：先完整写英文 `PAPER_REVIEW_REPORT.md`，再完整翻译成中文 `PAPER_REVIEW_REPORT_CN.md`；详细程度完全一致，不混杂中英文。可选再用 pandoc 导出宽页面 PDF。
- 每个问题包含：**编号、维度、规则来源、位置（文件/页/节 + 可搜索原文）、严重程度、优先级、原文证据、问题说明、修改建议**；参考文献问题附验证 URL。
- 严重程度：🔴 FAIL（必须修复）/ 🟡 WARN（应当修复）/ 🟢 PASS / 🔵 INFO；优先级：P0 / P1 / P2。
- 报告开头必须有“需人工复核”免责声明；结尾给出 Agent E 的冲突裁决表与 Action Items（Must Fix / Should Fix / Nice to Have）。

## 资源路由（按需读取）

- 完整流程、阶段产物格式、Agent 调度细节 → [references/workflow.md](references/workflow.md)
- A–F 各 Agent 的检查清单、规则映射与输出契约 → [references/agents.md](references/agents.md)
- Venue profile 选择、覆盖规则、ML 顶会与生物医学期刊差异 → [references/venues/README.md](references/venues/README.md)、[ml-conference.md](references/venues/ml-conference.md)、[biomed-journal.md](references/venues/biomed-journal.md)
- Venue 层静态初筛脚本 → `scripts/venue_checks.py`（用法：`python3 scripts/venue_checks.py <论文目录> --profile biomed-journal --out paper_review_output/phase2_venue_results.md`）
- LaTeX / Markdown / Word / PDF 读取与编译、降级方案 → [references/input-formats.md](references/input-formats.md)
- 规则编号总表（来源、说明、机器/LLM 可查、负责 Agent） → [references/rule-catalog.md](references/rule-catalog.md)
- 中英文报告模板 → [references/report-templates.md](references/report-templates.md)
- 原始指南全文 → `references/originals/`
- 程序化检查脚本 → `scripts/static_checks.py`（用法：`python3 scripts/static_checks.py <论文目录或文件> --out paper_review_output/phase2_results.md`）
- 安装与自检 → `scripts/install.sh`、`scripts/self_check.py`
