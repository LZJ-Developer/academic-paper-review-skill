# Venue Profile: `ml-conference`（ML/CV 顶会）

适用：NeurIPS、ICML、CVPR、ICLR、ECCV、AAAI 等以“短篇 + 匿名 + 截止日期 + OpenReview/CMT + 会议论文集”为特征的 venue。基线核对日期：2026-12-19；投稿前必须以当年官方 CFP/Author Guide 复核。

## 1. 典型硬性要求（以 2026 周期为例）

| 项目 | NeurIPS 2026 | ICML 2026 | CVPR 2026 | 检查 Agent |
|---|---|---|---|---|
| 正文页数 | 9 页（camera-ready 10），图/表计入 | 8 页（camera-ready 9），图/表计入 | 8 页，图/表计入；超出页只允许参考文献 | B/C |
| 参考文献/附录 | 不计页数，同一 PDF | 不计页数，同一 PDF | 正文后仅参考文献；附录/补充单独 | B/C |
| 模板 | 官方 `neurips_2026.sty`（仅 LaTeX；Word/RTF 不再支持）；不得改边距/字体 | 官方 `icml2026.sty`（仅 LaTeX，US Letter，双栏 10pt Times） | 官方 CVPR/CVF 模板 | B/C |
| 匿名 | 双盲；去作者、致谢、自引暴露、匿名代码链接 | 双盲 | 双盲；补充材料/视频也匿名；禁止用于绕过页数/匿名的外部链接 | A/B/D |
| 摘要 | 单段；无引用；避免未定义缩写 | 单段，官方建议 4–6 句 | 单段 | A/B |
| 强制表单/声明 | **NeurIPS Paper Checklist 必填**（缺失 desk reject）；伦理声明 | **Impact Statement**（Main Track 必填，独立不编号章节，不占页数） | Compute Reporting Form；伦理/利益相关声明 | F/B |
| 其他 | PDF ≤50MB；代码/数据补充 ZIP ≤100MB；`\linenumbers` | 投稿 PDF ≤50MB；camera-ready 无 supplementary 选项，改用存档链接 | 补充材料不强制审阅；rebuttal 单页 PDF 无附件 | 主 Agent/C |
| 引文核验 | 鼓励 | 官方有“Reference Correctness Check”，要求核实书目数据，尽量用已发表版替换 arXiv | 鼓励 | D |
| LLM 政策 | 见 Main Track Handbook（政策逐年变化，Phase 0 需查官方） | 见 CFP（政策逐年变化） | 见 Author Guidelines | 主 Agent |

> 页数、checklist、政策每年可能调整。Phase 0 应抓取当年官方 CFP 并写入 `phase0_scope.md`；不要把本表当作永久事实。

## 2. 评审标准与评审者预期

- **ICML 2026 四维评分**：`Soundness`（技术正确、claim 有实验/理论支撑）、`Presentation`（清晰、结构、定位、可复现细节）、`Significance`（问题重要、推进理解/能力/实践）、`Originality`（新洞见、新任务/方法/理论/数据/视角；也认可创造性的组合、现实应用、去掉限制性假设）。
- 评审者默认期待：
  - 问题与核心贡献能在摘要/前两页说清（G.2/G.3 的“矛盾—解决”叙事在 ML 顶会非常受用）；
  - 与强 baseline 的公平对比、消融、多数据集/设置、随机种子/方差/置信区间；
  - 计算成本/资源披露（CVPR Compute Reporting，ICML/NeurIPS checklist）；
  - 可复现性：代码/数据/超参/训练细节（附录承载）；
  - 与最近同期工作（concurrent work）的定位；
  - 伦理与更广泛影响（ICML Impact Statement、NeurIPS Ethics）。
- 与生物医学期刊最大的差别：**会议评审看“贡献是否够新、够硬、够重要”，而不是“是否完整解决一个生物学/临床问题”**；不要求 reporting guideline 表单、临床试验注册等。

## 3. 结构与写作惯例

- **Figure 1 teaser**：第 1 页的核心图，最好不读正文/caption 就能懂任务、既有方法问题与本文方法；主结果图常占整行（见 Figure Guide）。
- **Introduction**：建立不可回避的矛盾（G.3）→ 一句话给出解决思路 → 明确贡献（G.2；可用 3–5 条 contribution bullets，但非强制）→ 可选论文组织段落。
- **Related Work**：原指南建议放 conclusion 前（S.6），2–3 段、每段 `\paragraph{}`（S.7）；注意很多 ML/CV 论文也放在 intro 后，**venue 不强制**，按论文叙事需要选择，但不要打断 motivation flow。
- **Method**：可用简短具体的 section 标题（S.9）；不要 subsubsection（S.10）；考虑伪代码（Figure Guide）。
- **Experiments**：主实验支撑核心 claim（G.4），ablation、失败案例、效率/算力分析；图表直接支撑 claim。
- **Limitations / Broader Impact / Ethics**：ICML 需 Impact Statement；NeurIPS 需 checklist 中伦理/局限回答；CVPR 有伦理审查。
- **Conclusion**：必须超越 abstract（S.8），可加 limitations 与未来工作。
- **Appendix**：与正文同标准（AP.1–AP.8），可无限长；正文提到的附录必须存在（AP.2）。

## 4. 语言与格式惯例

- 语言规则沿用 Writing Guide L.1–L.10、F.1–F.7（去 AI 词、不用 contraction、e.g./i.e. 后逗号、破折号少、粗体克制、数字精度、拼写一致）。
- 时态：方法/实验描述一般现在时为主；Related Work 可过去时（L.6）。
- 摘要 15–17 行（S.1）是基于双栏 8–9 页顶会的经验值；ICML 建议 4–6 句，以官方为准（B 按 PDF 或词数估算）。
- 缩写第一次出现写全称（L.8）；方法名用宏（P.3）。
- 典型 ML 用语可接受：`we propose`、`our method`、`state-of-the-art`（避免与 overclaim 混用，G.5）。

## 5. 图表与排版

- 全部遵循 `references/originals/figure-guide/`：Arial/Helvetica、字号接近 caption、矢量 PDF、示意图简洁纯黑细箭头、plot 宽略大于高、整数刻度、淡网格、无竖线表格、只加粗每列最好结果、caption 放下方且详细、核心图占整行、图表被正文引用、章节内节奏分布。
- 评审版式要点：LaTeX 自动排版后检查空白/挤压（LA.3）、无 widow line/paragraph（LA.4）、投稿版正文占满页数（SUB.1）、删作者批注/源码注释（SUB.3）。
- 附录同样检查段落长度与图表排版（AP.5–AP.8）。

## 6. 引用

- 作者-年份制（natbib）：`\citet`（句子成分）vs `\citep`（非句子成分）（C.5）。
- 格式：会议 4 字母缩写（CVPR/ICML/NeurIPS），arXiv 用 `@article`，删除 page/volume，优先发表版而非 arXiv（C.6）；ICML 明确要求尽量把 arXiv 引用换成 peer-reviewed 版本，并强调 bib 标题大小写保护（如 `{Markov}`）。
- 数量：主流方向常 60–90+（C.3，仅作参考）；引用密度均匀（C.4）；多引用按年份排序（C.9）；引用颜色柔和（C.10）。
- 每条引用用 WebSearch 核实（C.2；原 PROMPT Phase 5），绝不凭记忆判断发表状态。

## 7. 提交与传播惯例

- 评审：deadline 硬；rebuttal 通常 1 页或短回复、不许补新实验/附件；一轮/少量讨论后决定；不中改投下一周期。
- 录用后：camera-ready 多 1 页正文、补致谢、开源代码/模型、更新 arXiv comments。
- 传播（Writing Guide D.1–D.6）：arXiv、X/Twitter thread、project page/blog、5 分钟 video、talks；OpenReview 公开评审；不炒作（G.1）。
- 预印本：arXiv 鼓励；注意双盲期内匿名。

## 8. 对原始指南的适用性

| 原始指南条目 | 本 profile 下状态 |
|---|---|
| Writing Guide G/S/L/F/LA/C/AP/P/LLM/SUB/CR/D 全部 | 适用（除被下方 override 的项） |
| S.6 Related Work 放 conclusion 前 | 推荐偏好，非硬性；以叙事流畅为准 |
| S.1 Abstract 15–17 行 | 经验值；以当年 CFP/模板为准 |
| LLM.1–LLM.5 | 适用；同时遵守当年 venue LLM 政策（LLM.2） |
| SUB.1–SUB.4、CR.1–CR.4、D.1–D.6 | 适用（ML 会议生态） |
| Figure Guide 全部 | 适用 |
| PC Phase 1–6 流程 | 适用 |

## 9. 本 profile 特有规则编号（VENUE.ML.*）

- **VENUE.ML.1** 正文页数不超过当年规定（图/表计入）；超出页只放参考文献/附录。
- **VENUE.ML.2** 使用官方 LaTeX 模板，不修改边距/字体/行距。
- **VENUE.ML.3** 双盲：正文/附录/图/视频/代码链接/致谢均不泄露身份。
- **VENUE.ML.4** 强制表单完整（NeurIPS Paper Checklist / ICML Impact Statement / CVPR Compute Reporting Form，按 venue 适用）。
- **VENUE.ML.5** 匿名补充材料与正文同期提交；不使用绕过页数/匿名的外部链接。
- **VENUE.ML.6** 引文真实性检查（ICML Reference Correctness Check 等），arXiv 条目尽量替换为已发表版。
- **VENUE.ML.7** 摘要为单段、无引用、长度符合当年要求（ICML 建议 4–6 句）。
- **VENUE.ML.8** 算力/资源披露（如 venue 要求）。
- **VENUE.ML.9** 遵守当年 LLM 使用政策并在需要时声明。
- **VENUE.ML.10** 伦理/更广泛影响声明（按 venue 要求）。
