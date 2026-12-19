# 报告模板（英文 / 中文）

先完整写英文 `PAPER_REVIEW_REPORT.md`，再完整翻译为中文 `PAPER_REVIEW_REPORT_CN.md`。两文件详细程度必须完全一致；不混排中英文；不删节。以下为结构模板。生物医学模式（Agent F 启用）时包含 7.5 节；ML 顶会模式可省略 7.5 节并在第 2 节保留 venue 合规表。

---

## English Template — `PAPER_REVIEW_REPORT.md`

```markdown
# Academic Paper Review Report

> **Disclaimer**: This report was produced by automated checks (Python scripts + LLM agents) guided by the Zhuang Liu Lab Writing Guide, Figure & Table Guide, and AI Paper Checking Meta Prompt, plus the selected venue profile. Automated checks can have both false positives and false negatives. **Every finding must be independently verified by the authors before making changes.** No source file was modified during this review.

## 0. Review Metadata
- Paper / project: <title or directory>
- Input format(s): LaTeX / Markdown / Word / PDF
- Source files inspected: <list>; Compiled PDF: <path or NOT CHECKED reason>
- Target venue: <venue>
- **Selected venue profile**: `ml-conference` | `biomed-journal`
- Venue guideline source(s): <URLs + checked date | "not retrieved: reason">
- Rule precedence: Venue guidelines > Original guides (Writing / Figure / AI Paper Checking) > General best practice
- Agent F enabled: yes/no (reason)
- Review date: <date>

## 1. Summary
- Counts: 🔴 FAIL: N | 🟡 WARN: N | 🟢 PASS: N | 🔵 INFO: N
- By dimension: A Story/Argument: .. | B Language/Structure: .. | C Figures/Layout: .. | D References: .. | F Statistics/Reporting/Compliance (if enabled): ..
- All FAIL items (ID + one-line summary + searchable location): ...
- All WARN items (ID + one-line summary + searchable location): ...
- Top P0 priorities (max 10): ...

## 2. Scope, Venue Rules & Limitations
### Venue-specific requirements table
| Requirement (VENUE.*) | Venue requirement | Source (URL + date) | Status (Met / Partial / Missing / N/A) | Evidence |
### Venue Override Table (guide rules overridden by venue)
| Original guide rule | Status (Applicable / Recommended / Overridden by venue / N/A) | Handling / note |
### Conflicts between venue and guides and how resolved
### Items NOT CHECKED and why

## 3. Phase 2 — Automated Static Checks
- General script (`phase2_results.md`): <PASS/FAIL/WARN counts and notable findings>
- Venue script (`phase2_venue_results.md`): <counts and notable findings>

## 4. Agent A — Story, Novelty & Argumentation
### Key Findings
| ID | Rule | Severity | Priority | Location & Searchable Evidence | Issue | Suggested Fix |
### Section-by-Section Holistic Review
#### Abstract / Introduction / Method / Experiments / Related Work / Conclusion / Appendix ...
- Weaknesses (ranked): ...
- Strengths (ranked): ...
### Claim–Evidence Alignment Table
| Claim (quote) | Where | Supporting evidence | Sufficiency | Gap / suggestion |

## 5. Agent B — Language, Structure & Terminology
### Findings Table
| ID | Rule | Severity | Priority | Location & Searchable Evidence | Issue | Suggested Fix |
### Abstract / Word Count / Section Structure Compliance
| Item | Limit / requirement | Actual | Status | Note |
### Terminology / Abbreviation Consistency Table
| Term variant found | Locations | Recommended unified form |
### Paragraph / Structure Audit

## 6. Agent C — Figures, Tables, Fonts, Captions & Layout
### Findings Table
| ID | Rule | Severity | Priority | Location & Searchable Evidence | Issue | Suggested Fix |
### Per-Figure / Per-Table Audit
| Fig/Table | Page | Raw file | Font OK? | Size OK? | Vector/Resolution? | Caption position/detail | Scale bar / stats / n | Referenced? | Issues |
### Page-level Visual Audit (every page incl. appendix)
- Page N: ...

## 7. Agent D — References, Citation Authenticity & Format
### Summary Statistics
- Total bib entries: N | Verified: N | Published version available (update suggested): N | Issues: N | UNVERIFIED: N
### Per-Entry Verification Table
| Key | Verified? | Title/Authors/Year OK? | Published venue | Verification URL | Issue | Suggested correction |
### In-text Citation Findings
| ID | Rule | Severity | Priority | Location & Searchable Evidence | Issue | Suggested Fix |
### Citation Style Compliance
- Style required by venue (author-year vs Vancouver numbered vs SCIMED): ...
- In-text / reference-list format status: ...

## 7.5 Agent F — Statistics, Reporting Standards & Declarations (biomedical mode)
### Findings Table
| ID | Rule | Severity | Priority | Location & Searchable Evidence | Issue | Suggested Fix |
### Statistics Audit Table
| Item (n, replicates, randomization, test, p, effect size, CI, error bars, ...) | Reported? | Evidence / location | Gap | Needed from authors |
### Reporting Guideline Checklist
- Study type: ... → Guideline: CONSORT / STROBE / PRISMA / ARRIVE / STARD / TRIPOD / COREQ / N/A
| Guideline item | Status | Evidence | Note |
### Declarations Checklist
| Declaration | Present? | Location | Issue / suggestion |
| Data Availability | ... |
| Code Availability | ... |
| Author Contributions | ... |
| Competing Interests | ... |
| Funding | ... |
| Ethics approval / consent / trial registration | ... |
| Key Resources Table / RRIDs | ... |
| Reporting Summary (Nature) | ... |
| Author Summary / Highlights / Graphical Abstract | ... |
| LLM use disclosure | ... |
> Missing values are marked `MISSING — author must provide`; they are never filled in by the checker.

## 8. Agent E — Synthesis, Conflicts & Revision Roadmap
### Conflict Resolution Table
| Conflict | Agents/Rules involved | Precedence applied | Decision | Needs user decision? |
### Revision Roadmap
| Priority | ID(s) | Area | Action | Acceptance criterion | Can AI do it, or author must provide data? |
### Action Items
- **Must Fix (P0)**: ...
- **Should Fix (P1)**: ...
- **Nice to Have (P2)**: ...

## 9. Appendix
- Full rule-coverage matrix / additional notes / commands used
```

### PDF export (optional, only if `pandoc` and fonts exist)

```bash
pandoc PAPER_REVIEW_REPORT.md -o PAPER_REVIEW_REPORT.pdf \
  --from markdown-raw_tex --pdf-engine=xelatex \
  -V geometry:margin=0.7in -V geometry:paperwidth=10in -V fontsize=10pt \
  -V "mainfont=Helvetica Neue" --toc

pandoc PAPER_REVIEW_REPORT_CN.md -o PAPER_REVIEW_REPORT_CN.pdf \
  --from markdown-raw_tex --pdf-engine=xelatex \
  -V geometry:margin=0.7in -V geometry:paperwidth=10in -V fontsize=10pt \
  -V "mainfont=Helvetica Neue" -V "CJKmainfont=PingFang SC" --toc
```

---

## 中文模板 — `PAPER_REVIEW_REPORT_CN.md`

```markdown
# 学术论文审查报告

> **免责声明**：本报告由 Python 脚本与 LLM Agent 依据普林斯顿 Zhuang Liu Lab 的 Writing Guide、Figure & Table Guide、AI Paper Checking Meta Prompt 及选定的 venue profile 自动生成。自动检查同时存在误报和漏报，**每一条结论都必须由作者自行核实后再决定是否修改**。本次审查未修改任何论文源文件。

## 0. 审查元信息
- 论文/项目：<标题或目录>
- 输入格式：LaTeX / Markdown / Word / PDF
- 已检查源文件：<列表>；编译 PDF：<路径或未检查原因>
- 目标期刊/会议：<venue>
- **选定 venue profile**：`ml-conference` | `biomed-journal`
- 采用的期刊规范：<URL + 核对日期 | 未获取原因>
- 规则优先级：目标 venue 规范 > 原始指南（写作 / 图表 / AI 论文检查）> 通用最佳实践
- 是否启用 Agent F：是/否（原因）
- 审查日期：<日期>

## 1. 总览
- 计数：🔴 FAIL: N | 🟡 WARN: N | 🟢 PASS: N | 🔵 INFO: N
- 分维度统计：A 故事/论证: .. | B 语言/结构: .. | C 图表/排版: .. | D 参考文献: .. | F 统计/报告/合规（如启用）: ..
- 全部 FAIL 项（编号 + 一句话摘要 + 可搜索位置）：...
- 全部 WARN 项（编号 + 一句话摘要 + 可搜索位置）：...
- 最高优先级 P0（最多 10 条）：...

## 2. 范围、期刊规范与限制
### 期刊专项要求表
| 要求（VENUE.*） | venue 规定 | 来源（URL + 日期） | 状态（满足/部分/缺失/不适用） | 证据 |
### Venue Override Table（被 venue 覆盖的原始指南规则）
| 原始指南规则 | 状态（适用/建议/被 venue 覆盖/N/A） | 处理方式/说明 |
### 期刊规范与原始指南冲突及处理方式
### 未检查项及原因

## 3. Phase 2 — 程序化静态检查
- 通用脚本（`phase2_results.md`）：<PASS/FAIL/WARN 计数与主要发现>
- Venue 脚本（`phase2_venue_results.md`）：<计数与主要发现>

## 4. Agent A — 科研故事、创新性与论证逻辑
### 主要发现
| 编号 | 规则 | 严重程度 | 优先级 | 位置与可搜索证据 | 问题 | 修改建议 |
### 逐 Section 整体评审
#### Abstract / Introduction / Method / Experiments / Related Work / Conclusion / Appendix ...
- Weaknesses（按重要性）：...
- Strengths（按重要性）：...
### Claim–证据对齐表
| Claim（原文引用） | 位置 | 支撑证据 | 是否充分 | 缺口/建议 |

## 5. Agent B — 学术语言、章节结构与术语一致性
### 发现表
| 编号 | 规则 | 严重程度 | 优先级 | 位置与可搜索证据 | 问题 | 修改建议 |
### 摘要/字数/章节结构合规表
| 项目 | 限制/要求 | 实际 | 状态 | 备注 |
### 术语/缩写一致性表
| 发现的写法变体 | 位置 | 建议统一写法 |
### 段落与结构体检

## 6. Agent C — 科研图表、字体、图注与排版
### 发现表
| 编号 | 规则 | 严重程度 | 优先级 | 位置与可搜索证据 | 问题 | 修改建议 |
### 逐图/逐表审查
| 图/表 | 页 | 原始文件 | 字体合规 | 字号合规 | 矢量/分辨率 | 图注位置/详细度 | scale bar/统计/n | 正文引用 | 问题 |
### 逐页视觉审查（含 appendix）
- 第 N 页：...

## 7. Agent D — 参考文献、引用真实性与格式
### 统计汇总
- bib 条目总数：N | 已验证：N | 有正式发表版（建议更新）：N | 有问题：N | 无法验证：N
### 逐条核验表
| Key | 已验证 | 标题/作者/年份正确 | 正式发表 venue | 验证 URL | 问题 | 建议修正 |
### 正文引用发现
| 编号 | 规则 | 严重程度 | 优先级 | 位置与可搜索证据 | 问题 | 修改建议 |
### 引用样式合规
- venue 要求的样式（作者-年份 / Vancouver 编号 / SCIMED）：...
- 文内引用与参考文献表格式状态：...

## 7.5 Agent F — 统计报告、Reporting Standards 与声明合规（生物医学模式）
### 发现表
| 编号 | 规则 | 严重程度 | 优先级 | 位置与可搜索证据 | 问题 | 修改建议 |
### 统计审查表
| 项目（n、重复、随机化、检验、P 值、效应量、CI、误差棒等） | 是否报告 | 证据/位置 | 缺口 | 需作者提供 |
### Reporting Guideline 对照表
- 研究类型：... → 对应指南：CONSORT / STROBE / PRISMA / ARRIVE / STARD / TRIPOD / COREQ / N/A
| 指南条目 | 状态 | 证据 | 备注 |
### 声明清单
| 声明 | 是否存在 | 位置 | 问题/建议 |
| Data Availability | ... |
| Code Availability | ... |
| Author Contributions | ... |
| Competing Interests | ... |
| Funding | ... |
| 伦理审批/知情同意/临床试验注册 | ... |
| Key Resources Table / RRID | ... |
| Reporting Summary（Nature） | ... |
| Author Summary / Highlights / Graphical Abstract | ... |
| LLM 使用声明 | ... |
> 缺失项只标 `MISSING — 需作者提供`，检查者绝不代填。

## 8. Agent E — 汇总、冲突裁决与修改路线图
### 冲突处理表
| 冲突 | 涉及 Agent/规则 | 适用优先级 | 裁决 | 是否需用户决定 |
### 修改路线图
| 优先级 | 编号 | 领域 | 修改动作 | 验收标准 | AI 可代改还是需作者补数据 |
### 行动清单
- **必须修复（P0）**：...
- **应当修复（P1）**：...
- **可选优化（P2）**：...

## 9. 附录
- 规则覆盖矩阵 / 其他说明 / 使用的命令
```
