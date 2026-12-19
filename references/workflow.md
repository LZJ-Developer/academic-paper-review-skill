# 论文审查工作流（Workflow）

本文件定义从读取论文到交付中英文报告的完整流程。规则编号来自 `references/originals/` 中的原始指南（见 `references/rule-catalog.md`）。

## 目录约定

- 论文源目录：`<paper_dir>`（用户给出的目录或文件所在目录）。
- 审查产物目录：`<paper_dir>/paper_review_output/`（只写这里，绝不改 `<paper_dir>` 下任何源文件）。
- 若用户指定输出目录，以用户指定为准。

产物清单：

```text
paper_review_output/
├── phase0_scope.md         # 输入类型、目标期刊规范、优先级与假设
├── phase1_inputs.md        # 文件清单、主 tex/PDF/图/bib、编译记录、可检查项与限制
├── phase2_results.md       # 通用静态脚本结果
├── phase2_venue_results.md # venue 层静态初筛结果
├── phaseA_results.md       # Agent A 故事与论证
├── phaseB_results.md       # Agent B 语言与结构
├── phaseC_results.md       # Agent C 图表与排版
├── phaseD_results.md       # Agent D 参考文献与引用
├── phaseF_results.md       # Agent F 统计/声明/reporting guideline（条件启用）
├── phaseE_results.md       # Agent E 汇总、冲突、路线图
├── PAPER_REVIEW_REPORT.md      # 英文终稿
├── PAPER_REVIEW_REPORT_CN.md   # 中文终稿（完整翻译）
└── PAPER_REVIEW_REPORT*.pdf    # 可选
```

## 通用行为准则（对应原 PROMPT：Rules of Conduct）

1. **全量检查，不 sample**：每条规则、每段正文与 caption、每张图/表、每个 bib 条目都查；列出全部 FAIL/WARN。
2. **可搜索证据**：每个问题给原文精确字符串；格式示例：
   - `Search: "substantially more than commonly assumed"` — claim 无引用（C.4 / L.4）
   - `Search: "\citep{tong2024mmvp}"` — 此处作句子主语，应为 `\citet`（C.5）
   - `Figure 7, p.13 — search "cross-task transfer" in caption — heatmap 数字过小`（Fig 字体/字号）
   禁止只写 `Line 632` 或“部分图字太小”。
3. **随做随写**：每个阶段/每个 Agent 完成后立即写文件。
4. **文档可能被编辑**：每次检查重新读取源文件，不依赖旧缓存；行号仅作辅助。
5. **安全**：未经用户明确确认，不修改原稿；不虚构文献、实验、数据、URL。

## Phase 0：范围、Venue Profile 与目标期刊规范

目标：明确“用什么标准审”。先读 `references/venues/README.md`。

1. 识别输入格式（见 `input-formats.md`）：LaTeX（`.tex`+`.bib`+PDF）、Markdown、Word `.docx`、PDF，或混合。
2. 确定目标 venue 与 profile：
   - 用户指定了期刊/会议 → 采用，并映射到 `ml-conference` 或 `biomed-journal`。
   - 未指定 → 从模板/文件名/页数/字数/摘要形式/参考文献样式推断（如 `icml2026.sty`、`neurips_*.sty`、CVPR 模板 → `ml-conference`；Nature/Cell/PLOS/Bioinformatics/Word 模板、结构化摘要、Vancouver 引用 → `biomed-journal`）。
   - 仍无法确定 → 询问用户一次；若用户不指定或要求直接开始，默认 `ml-conference`（通用顶会）并在 `phase0_scope.md` 明确写出假设。
3. 读取对应 profile 全文：`ml-conference.md` 或 `biomed-journal.md`（交叉期刊如 Nature Machine Intelligence / Nature Methods / Cell Systems 用 `biomed-journal` 并启用其中交叉期刊说明；MICCAI/ISMB/RECOMB 用 `biomed-journal` 的生物医学会议条目）。
4. 获取/核对 venue 官方规范：有网络时 WebFetch 官方 author guidelines / CFP / style files，记录 URL 与核对日期；无法联网时使用 profile 基线并标注“未联网复核”。
5. 建立 **Venue override table**：列出每条原始指南规则在本 venue 下是“适用 / 建议 / 被 venue 覆盖（豁免）/ 不适用”，至少覆盖摘要、Related Work 位置、章节顺序与 Methods 位置、字数/页数、引用格式与数量、图表规则、强制声明与 checklist、匿名/双盲、LLM 政策。
6. 建立优先级：`目标 venue 规范 > 原始指南 > 通用最佳实践`；预判冲突点（如 ML 指南的摘要行数/Related Work 位置 vs 生物医学结构化摘要/IMRAD；期刊字数限制 vs 指南“核心贡献要详细”；图注位置、表格竖线、字体、页数压缩）。
7. 写入 `phase0_scope.md`：输入格式、venue、Selected profile、官方规范来源 URL + 核对日期、venue 专属要求表、Venue override table、假设、需用户确认项、是否启用 Agent F。

## Phase 1：读取与准备论文

1. **LaTeX**：找到含 `\begin{document}` 的主 `.tex`；读完整 `.tex` 与全部 `.bib`；记录全部 `\includegraphics{...}` 路径。若缺 PDF，尝试编译（见 `input-formats.md`）；编译失败则记录错误并按可用材料继续（视觉项标为无法检查）。
2. **Markdown**：读全文、图片引用、引用方式。
3. **Word**：用可用工具提取段落、标题样式、图注、图片、表格、引用域；尽量转出 PDF 供视觉检查。
4. **PDF**：记录页数；用视觉+文本方式按页读取。
5. 确认 Appendix、补充材料、图源文件是否存在。
6. 写入 `phase1_inputs.md`：文件清单、主文件、PDF 路径、页数、图片清单、bib 条目数、编译记录、缺失项、因格式导致的检查限制（例如纯 PDF 无法检查 `\citet`/bib 字段/矢量导出）。

## Phase 2：程序化检查（Python）

对以下可机检规则运行脚本（仅依赖 Python 标准库）：

```bash
python3 <skill_dir>/scripts/static_checks.py <paper_dir> --out <paper_dir>/paper_review_output/phase2_results.md
```

脚本覆盖（详见脚本头部说明与 `rule-catalog.md` 中“Script”项）：禁用词、AI 套话、缩写形式、e.g./i.e. 逗号、破折号数量、粗体滥用、小数精度、数字数学模式一致性、subsubsection、单 subsection 的 section、段落长度估算、abstract 行数、related work 段数、`\citep`/`\citet` 启发式、引用前缺空格、多引用时间顺序、bib 字段完整性/重复/页码卷号/arXiv 版本、图文件格式（PNG/JPG 非矢量）、图表 label/caption/引用完整性、表格竖线、caption 位置与字号设置、Appendix 引用与命名、重复词、TODO/批注残留、缩写首次定义启发式。

脚本结果是**初筛**：Phase 3 的 Agent 必须复核所有脚本发现（双重检查），并把脚本无法判断的条目交给 LLM/视觉检查。脚本未覆盖或无法运行的规则，不得视为 PASS。

写入 `phase2_results.md` 后，将其中 FAIL/WARN 摘要附到各 Agent 的任务说明里。

### Venue 层初筛

再运行 venue profile 对应的静态初筛：

```bash
python3 <skill_dir>/scripts/venue_checks.py <paper_dir> --profile ml-conference --out <paper_dir>/paper_review_output/phase2_venue_results.md
# 或 --profile biomed-journal
```

`venue_checks.py` 是初筛，检查摘要词数/结构化字段、页数/字数提示、必需声明（Data/Code Availability、Author Contributions、Competing Interests、Funding、Ethics）、统计报告关键词（n、P 值、误差棒定义、检验名称）、reporting guideline 关键词、scale bar/RRID/Highlights/Graphical Abstract、引用样式（Vancouver 编号 vs 作者-年份）、匿名泄露线索、NeurIPS checklist/ICML Impact Statement 等。结果作为 `phase2_venue_results.md` 附给各 Agent 复核；不能机判的项目仍需 Agent B/C/D/F 检查。

## Phase 3：多 Agent 并行分审（A–D，生物医学模式加 F）

使用并行子 Agent（Claude Code：同一条消息中多次调用 Agent 工具）。每个 Agent：

- 读取：`references/agents.md` 对应小节、相关原始指南全文（中英文互参：`references/originals/writing-guide/README_CN.md` 与 `README.md`；图表类读 `figure-guide/` 两版；D 另读 `ai-paper-checking/PROMPT_CN.md`）、`references/venues/` 中 `phase0_scope.md` 选定的 venue profile、`phase0_scope.md`、`phase1_inputs.md`、`phase2_results.md`、`phase2_venue_results.md`。
- 只读源文件；只写自己的 `phaseX_results.md`。
- 每条发现使用统一 schema（见下）。
- 完成后向主 Agent 返回：问题计数、最严重 5 条、需其他 Agent 或用户决策的事项。

每个 Agent 的详细检查清单见 `references/agents.md`。原则性分工：

| Agent | 负责维度 | 主要规则来源 | 必读材料 |
|---|---|---|---|
| A | 科研故事、创新性、论证逻辑、逐 Section 整体评审、venue 叙事惯例（teaser/贡献列表 vs IMRAD/Results-first） | Writing Guide G.1–G.5、S.1–S.12；原 PROMPT Phase 4；VENUE.ML.* / VENUE.BIO.* 叙事项 | `.tex`/文本全文、abstract/intro/method/experiments/conclusion、附录、venue profile |
| B | 学术语言、章节结构、术语与格式一致性、摘要/Author Summary/Highlights、字数与章节顺序、Appendix 文本 | Writing Guide L.1–L.10、F.1–F.7、AP.1–AP.4；S 中段落级规则；VENUE.* 摘要/结构/字数项 | 源文本 + 编译 PDF（段落行数/排版文本）、venue profile |
| C | 科研图表、字体、图注、表格、排版与节奏；多面板/scale bar/统计标注/Graphical Abstract | Figure & Table Guide 全部；Writing Guide LA.1–LA.4、AP.5–AP.8；VENUE.* 图表项 | 原始图文件、编译 PDF 每页、`.tex` 图表环境、venue profile |
| D | 参考文献、引用真实性、格式与引用规范（ML 作者-年份 vs 生物医学 Vancouver/SCIMED） | Writing Guide C.1–C.10；原 PROMPT Phase 5；VENUE.* 引用项 | `.bib`、正文引用、WebSearch、venue profile |
| F（条件启用） | 统计报告、reporting guideline、数据/代码/伦理等声明合规 | VENUE.BIO.4–VENUE.BIO.12、VENUE.BIO.15；Nature Reporting Summary 统计项；CONSORT/STROBE/PRISMA/ARRIVE/STARD/TRIPOD/COREQ | 源文本、图注、方法/统计章节、Data/Code/License/声明段、补充材料；WebSearch 核对期刊政策 |

统一发现 schema（写入各 `phaseX_results.md`）：

```markdown
### [A-01] 标题
- Dimension: Story / Language / Figures / References / Layout
- Rule: G.3 / Fig-Font / C.2 / Venue:…
- Severity: 🔴 FAIL | 🟡 WARN | 🟢 PASS | 🔵 INFO
- Priority: P0 | P1 | P2
- Location: 文件 + 节/页 + 可搜索原文（`Search: "..."`）
- Evidence: 原文引用或截图/页描述
- Issue: 问题说明
- Suggested fix: 具体修改建议（不改原稿）
- Needs user decision: yes/no
```

## Phase 4：Agent E 汇总、冲突识别与修改方案

Agent E 读取 `phase2_results.md`、`phase2_venue_results.md` 与 `phaseA–D_results.md`（以及启用时的 `phaseF_results.md`）（不重新检查）：

1. 去重与合并（同一位置多 Agent 重复报告 → 合并并保留最严格/最准确判断）。
2. **冲突识别与仲裁**：列出冲突对（例如 A 建议扩充方法细节 vs 版面限制；B 要求改术语 vs C 图中标签已固定；期刊要求表格竖线/图注在上 vs 指南相反；期刊页数限制 vs LA.1；ML 指南的摘要行数/Related Work 位置/贡献列表 vs 生物医学结构化摘要/IMRAD/叙述式贡献）。按 `目标 venue 规范 > 原始指南 > 通用实践` 裁决，写明理由与需用户拍板项。
3. 严重度校准：区分硬违规（期刊格式、引用错误、事实风险）、指南偏离、风格建议。
4. 生成修改路线图：P0（投稿前必须）、P1（强烈建议）、P2（可选）；按“改文字 / 改图 / 补实验或分析 / 核实文献 / 调版式”分类；每项关联发现编号。
5. 写入 `phaseE_results.md`。

## Phase 5：生成中英文报告

严格按 `references/report-templates.md`：

1. 先写完整英文 `PAPER_REVIEW_REPORT.md`。
2. 再完整翻译为中文 `PAPER_REVIEW_REPORT_CN.md`；详细程度一致，不删节、不混排。
3. 报告开头放免责声明（自动检查可能误报/漏报，所有条目需人工复核）。
4. 报告结构：Summary（计数 + 全部 FAIL/WARN 列表）、Scope & Venue Precedence（含 Venue override table 与官方规范核对记录）、Phase 2 自动检查（通用 + venue 层）、Agent A–D 分维度发现、Agent F（如启用：统计与报告合规、声明完整性、reporting guideline 对照）、Agent E 冲突裁决与修改路线图、Action Items（Must/Should/Nice）、Appendix（未检查项/限制）。
5. 可选 PDF：若存在 `pandoc` 与中文字体，按模板末尾命令导出宽页面 PDF；否则跳过并说明。

## Phase 6：交付前自检

- 中英文两份报告都存在且结构对应；
- 每条发现都有可搜索原文、严重程度、优先级、建议；
- 引用类发现都附验证 URL 或明确标注 UNVERIFIED；
- 没有编造任何文献/数字/URL；
- 选定的 venue profile 与 override table 已写入报告；被 venue 覆盖的原始指南条目未被误报 FAIL；
- 生物医学模式下统计/声明/reporting guideline 检查已执行（Agent F），缺失项只标缺失、未代填数据；
- 原稿文件未被修改（可用 `git status` 或文件 mtime/哈希说明）；
- 回复用户：目标 venue 与 profile、假设、问题总数（按维度与严重度）、Top P0 问题、如何查看报告、是否需要进入“经确认后的修改”阶段。
