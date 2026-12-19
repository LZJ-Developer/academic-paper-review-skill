# Venue Profiles（目标期刊/会议规范层）

本目录把“目标期刊/会议规范”做成可切换的 profile。Phase 0 必须先选定一个 profile，再决定哪些原始指南规则生效、哪些被 venue 规范覆盖。

## 可用 profile

| Profile | 适用对象 | 文件 | 典型 venue |
|---|---|---|---|
| `ml-conference` | ML / CV / NLP 等计算机顶会与同风格会议 | [ml-conference.md](ml-conference.md) | NeurIPS、ICML、CVPR、ICLR、ECCV、AAAI |
| `biomed-journal` | 生物医学/计算生物学期刊，以及生物医学会议 | [biomed-journal.md](biomed-journal.md) | Nature、Nature Methods、Nature Machine Intelligence、Cell / Cell Press STAR Methods、PLOS Computational Biology、eLife、Bioinformatics、NEJM/Lancet/JAMA；MICCAI、ISMB/ECCB、RECOMB |

> 两个 profile 内的具体数字（页数、字数、摘要词数、图表规格）每年/每刊会变。Phase 0 有网络时应 WebFetch 官方 CFP/Author Guide 复核，并在 `phase0_scope.md` 写明“来源 URL + 核对日期”；无网络时使用本文件的基线并标注“未联网复核”。

## 选择流程（Phase 0）

1. 用户明确指定 venue → 直接用对应 profile，并提取该 venue 的专属条目。
2. 未指定 → 从模板/文件名/页数/参考文献样式推断：
   - `neurips_*.sty` / `icml*.sty` / `cvpr*.sty` / 双栏 8–9 页 → `ml-conference`
   - Nature/Cell/Elsevier/PLOS/OUP/Word 模板、结构化摘要、Vancouver 引用 → `biomed-journal`
   - 无法判断 → 询问用户一次；仍不指定则默认 `ml-conference`（通用顶会），并在报告写明假设。
3. 交叉 venue（Nature Machine Intelligence、Nature Methods、Cell Systems）：选 `biomed-journal`，同时启用其中“交叉期刊/ML 友好期刊”附加检查（数据/代码声明、可复现性、ML 基线/消融）。
4. 生物医学会议（MICCAI、ISMB/ECCB、RECOMB）：选 `biomed-journal` 中的“生物医学会议”小节；ISMB 按 Bioinformatics 格式，MICCAI 按 LNCS 8 页 + 双盲。

## 优先级与覆盖规则

`目标 venue 官方规范 > 原始指南（Writing Guide / Figure Guide / AI Paper Checking）> 通用最佳实践`

- 原始指南中与 venue 冲突的条目 **不报 FAIL**，而是在报告“Venue override table”中记录“已按 venue 覆盖/豁免”，例如：
  - ML 顶会“Related work 放 conclusion 前 / 摘要 15–17 行 / Figure 1 teaser / 双盲 / NeurlPS checklist”在生物医学期刊模式不适用。
  - 生物医学“Methods 放 Discussion 之后或 STAR Methods / 结构化摘要 / Vancouver 编号引用 / 字数限制 / 统计报告细则 / 数据代码声明”在 ML 顶会模式不强制（但数据/代码可得性仍可作为 INFO 建议）。
- 原始指南的通用部分（为读者写作、不 overclaim、语言清晰、引用真实、图表 Arial/Helvetica/矢量导出/无竖线表格/配色色弱友好）在两个 profile 下都保留。
- 每个 profile 文件中用 `**VENUE.ML.\***` / `**VENUE.BIO.\***` 给出规则编号，便于 Agent E 与报告引用；规则索引见 `references/rule-catalog.md` 的 Venue Layer 一节。

## 使用方式

- 主 Agent 在 `phase0_scope.md` 写入：`Selected profile`、`Venue`、`Official guideline source (URL, checked date)`、`Venue override table`、`Applicable checks`。
- Agent A–F 启动时读取 `phase0_scope.md` 与对应 profile；只执行 profile 标记为适用的检查。
- `scripts/venue_checks.py --profile ml-conf|biomed-journal` 可对文本/`.tex`/`.docx` 做 venue 层静态初筛（声明缺失、摘要词数、结构化摘要、统计报告关键词、引用样式等）。
