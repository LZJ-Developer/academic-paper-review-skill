# Venue Profile: `biomed-journal`（生物医学期刊与生物医学会议）

适用：Nature / Nature Methods / Nature Machine Intelligence、Cell / Cell Press（STAR Methods）、PLOS Computational Biology、eLife、Bioinformatics、医学期刊（NEJM / Lancet / JAMA / BMJ）以及生物医学会议（MICCAI、ISMB/ECCB、RECOMB）。基线核对日期：2026-12-19；具体数字与政策以期刊当前 Author Guide 为准，Phase 0 必须联网复核能复核的部分。

## 1. 总体特征（与 ML 顶会的核心差异）

1. **篇幅按字数而非页数**：正文常 2,500–7,000 词，图/表数量单独限制（常见 ≤6 display items）；Methods 往往不计入正文字数。
2. **结构以 IMRAD 或 Results-first 为主**：Introduction → Results → Discussion → Methods（Nature/eLife/PLOS Comp Biol 把 Methods 放 Discussion 之后；医学期刊把 Methods 放 Results 之前）；Cell 用结构化 **STAR Methods**。
3. **摘要形式多样**：单段 ~150 词（Nature/Cell/NMI）或半结构化/结构化 250–350 词（医学期刊、Bioinformatics）；PLOS Comp Biol 还要 **Author Summary 150–200 词**；Cell 需要 **Highlights**（3–4 条 ≤85 字符）和 **Graphical Abstract**（1200×1200 px）。
4. **统计报告是硬要求**：精确 n、重复类型（生物学/技术）、误差棒与中心趋势定义、检验名称、单/双侧、多重比较校正、**精确 P 值**、效应量/置信区间、随机化/盲法/样本量依据；Nature 用 **Reporting Summary** 表单。
5. **合规声明齐全**：Data Availability（含仓库/accession/DOI）、Code Availability（含版本/license）、Author Contributions、Competing Interests、Funding、Acknowledgements、伦理审批（IRB/IACUC）与知情同意、临床试验注册号；Cell 还要 **Key Resources Table + RRID**（抗体/细胞系/软件/数据集）。
6. **Reporting guidelines**：RCT → CONSORT；观察性研究 → STROBE；系统综述/meta → PRISMA；动物实验 → ARRIVE；诊断准确性 → STARD；预测模型 → TRIPOD；定性研究 → COREQ/SRQR。投稿时通常需要上传 checklist 与 flow diagram。
7. **图表偏“多面板复合图”**：显微图必须有 **scale bar**；凝胶/印迹必须有 marker 与未裁剪原图（source data）；面板标号规则（Nature 小写粗体 8 pt；Cell 大写粗体）；图注要写 n、统计检验、误差棒、scale bar 长度、重复类型。
8. **评审流程**：编辑初筛（Nature 系尤其看 advance/importance/broad interest）→ 2–3 位审稿人 → **major revision（常 3–6 个月）** → point-by-point response → 多轮 → 接收后 copy-editing/proof；单盲为主（eLife 等公开评审例外）。
9. **语言与语气**：克制、限定条件明确；**避免 novel / new / first 等夸大词**（Nature Machine Intelligence 明确建议避免）；Results 用过去时；贡献以叙述段落呈现，**不写 ML 式 contribution bullet list**。
10. **宣发**：bioRxiv/medRxiv 预印本、期刊 press release（有 embargo）、graphical abstract、Highlights、News & Views；与 ML 会议的 X thread/OpenReview 文化不同。

## 2. 代表性 venue 速查表

| Venue | 正文长度 | 摘要 | 结构/关键特殊项 | 参考文献 | 图表 |
|---|---|---|---|---|---|
| **Nature（Article）** | ~3,000 词（弹性至 ~3,500），最多 6 display items | 单段 ~150 词，无引用，通常无小标题 | 无 Introduction 标题；Results/Discussion 后接 **Methods（在线发表）**；Reporting Summary；Data/Code Availability；Extended Data | Vancouver 编号（上标），主文常见 30–50 篇，更多可放 Methods | 宽 89/183 mm；Arial/Helvetica 5–7 pt；面板 a,b,c 8 pt 粗体小写；照片 300 dpi、线图 1000 dpi；scale bar；Source Data |
| **Nature Methods** | 2,500–3,500 词 | ~150 词，无引用 | Article 类型 ≤6 display items；Methods ~3,000 词；对新工具/软件要求可复现与基准比较 | ~30–50 篇 | 同上 |
| **Nature Machine Intelligence** | 3,000–3,500 词 | ~150 词，无引用 | Methods 后置；强调 code/data availability；避免 novel/new/first；交叉期刊：同时看 ML 可复现性 | ≤50 篇 | 同 Nature 系 |
| **Cell / Cell Press（STAR Methods）** | ~7,000 词（或 ≤45,000 字符含空格），不含 STAR Methods/参考文献/补充图注 | 单段 ≤150 词，无引用；**Highlights** 3–4 条 ≤85 字符；**Graphical Abstract** 1200×1200 px、300 dpi | **STAR Methods**：Key Resources Table、Resource Availability、Experimental Model and Study Participant Details、Method Details、Quantification and Statistical Analysis；RRID；Data/Code Availability | 作者-年份（Cell 风格），按需 | 宽 85/114/174 mm；Arial/Helvetica；面板 A,B,C 大写粗体；scale bar；凝胶 marker；详细图注含 n/统计 |
| **PLOS Computational Biology** | 无硬限制，鼓励简洁 | Abstract ≤300 词，无引用；**Author Summary 150–200 词**（第一人称、通俗） | 默认顺序：Intro → Results → Discussion → Materials and Methods（可前置并说明理由）；Results/Discussion 可合并；Vancouver 编号方括号引用 | Vancouver（ICMJE），前 6 作者 et al. | 首次提及按升序；图注放首次引用段后；支持 Supporting Information |
| **eLife** | <5,000 词（不含 Methods/参考文献/图注）；Short Report ≤1,500 词 | 150–200 词；医学类可用结构化摘要 ≤250 词 | Intro → Results → Discussion → **Materials and Methods**；公开评审/预印本友好 | 作者-年份/编号按期刊 | 图表精炼；强调透明与可复现 |
| **Bioinformatics（OUP）** | Original Paper ≤7 页（约 5,000 词）；Applications Note ≤4 页 | **结构化摘要 ≤150 词**：Motivation / Results / Availability and Implementation / Contact / Supplementary Information（Applications 版为 Summary / Availability…） | 计算生物/生信软件类；format-free 初投，接收后用 Oxford SCIMED 格式；超限 ≥20% 可能直接退回 | Oxford SCIMED（作者-年份），按姓氏字母排序 | 遵循 OUP 图规范；软件可用性必须写 |
| **医学期刊（NEJM / Lancet / JAMA / BMJ）** | 各刊规定（常 2,500–3,500 词） | **结构化摘要 250–350 词**：NEJM Background/Methods/Results/Conclusions；Lancet Background/Methods/Findings/Interpretation/Funding + Research in Context；JAMA Importance/Objective/Design, Setting, and Participants/Main Outcomes and Measures/Results/Conclusions and Relevance + 3 Key Points | 严格 **IMRAD**（Methods 在 Results 前）；CONSORT/STROBE/PRISMA/STARD/TRIPOD 等 checklist + flow diagram；临床试验注册；伦理审批与知情同意；Key Points | Vancouver 编号 | 统计图强调效应量与 CI、绝对风险等；表格含基线特征表、flow diagram |
| **生物医学会议：MICCAI** | LNCS 8 页（含图表） | 常规摘要 + 关键词 | 双盲；LNCS 模板；方法与实验结构接近 ML 会议 | LNCS 编号 | 接近 ML 会议；医学图像图需标注模态/预处理 |
| **生物医学会议：ISMB/ECCB（Bioinformatics 增刊）** | 按 Bioinformatics 论文格式 | Bioinformatics 结构化摘要 | 接近期刊；Proceedings 论文 | Oxford SCIMED | 按 OUP 规范 |
| **生物医学会议：RECOMB** | 会议 proceedings 页数限制（查当年 CFP） | 常规 | 计算生物理论/算法，接近 CS 会议 | 按 LNCS/proceedings | 按 proceedings |

> 表内数字为基线整理，部分来自官方页面摘要/第三方汇总；**提交前用官方 Author Guide 复核**并在 `phase0_scope.md` 记录 URL 与日期。

## 3. 生物医学期刊通用检查清单（Agent F 主责）

### 3.1 统计与实验设计报告（Statistics & Experimental Design）
- [ ] 每个实验组/条件的 **精确 n** 与单位；n 代表什么（动物/细胞/患者/样本）；生物学重复 vs 技术重复。
- [ ] 样本量依据（power analysis / 预实验 / 文献），若为探索性研究明确说明。
- [ ] 随机化与分层策略；盲法；纳入/排除标准；异常值处理。
- [ ] 中心趋势（mean/median）与离散度（SD/SEM/95% CI）；误差棒在图注定义。
- [ ] 统计检验名称、单/双侧、α 水平、正态性/方差齐性检验与假设满足情况。
- [ ] 多重比较校正方法。
- [ ] **精确 P 值**（除非 <0.001）；不只写 `ns`/`*`；给出检验统计量、自由度、效应量、置信区间。
- [ ] 小样本（n ≤ 10）尽量显示个体数据点（dot/box/violin）。
- [ ] 软件与版本（统计软件、包版本）。
- [ ] 图像/免疫印迹：未裁剪原图、marker、重复次数、定量方法。
- [ ] 细胞系：STR 鉴定、支原体检测、培养条件（如适用）。
- [ ] 人体研究：IRB 批准号、知情同意、临床试验注册号（如适用）。
- [ ] 动物研究：IACUC/伦理批准、物种/品系/性别/年龄、ARRIVE 要点。

### 3.2 Reporting Guidelines 对照
- [ ] 判断研究类型并核对相应 checklist：CONSORT（RCT）/ STROBE（观察性）/ PRISMA（系统综述与 meta）/ ARRIVE（动物）/ STARD（诊断准确性）/ TRIPOD（预测模型）/ COREQ 或 SRQR（定性）。
- [ ] 正文/补充材料是否包含 checklist 与 flow diagram（如适用）。
- [ ] 摘要是否包含结构化字段且与正文一致（医学期刊/CONSORT for Abstracts）。

### 3.3 声明与合规（Declarations & Compliance）
- [ ] **Data Availability Statement**：仓库名、accession 号/DOI、限制访问原因；强制数据库（GEO/SRA/PRIDE/PDB 等）是否已存放。
- [ ] **Code Availability**：GitHub 链接 + 版本/DOI + license + 运行说明；核心自定义算法是否可获取。
- [ ] **Author Contributions**（CRediT 或期刊格式）。
- [ ] **Competing Interests / Declaration of Interests**。
- [ ] **Funding / Grant numbers**。
- [ ] **Acknowledgements**（不含匿名泄露；双盲 venue 除外）。
- [ ] **Ethics statements**：IRB/IACUC 批准号、知情同意、临床试验注册号。
- [ ] **Key Resources Table / RRID**（Cell Press 及部分期刊）：抗体、细胞系、生物体、软件、数据集。
- [ ] **Reporting Summary**（Nature 系）：统计、软件与代码、数据三部分。
- [ ] **Graphical Abstract / Highlights / Author Summary / Keywords**（按 venue 要求）。
- [ ] **LLM/AI 使用声明**（按期刊政策）。
- [ ] 预印本/embargo/新闻发布政策（传播阶段）。

### 3.4 结构、语言与引用（与 ML 顶会的差异项）
- [ ] 摘要类型/词数/是否结构化/是否允许引用/是否需 Author Summary、Highlights、Graphical Abstract。
- [ ] 正文词数、display items 数量、Methods 位置（Discussion 后 / STAR Methods / IMRAD 前置）。
- [ ] 章节顺序：Introduction → Results → Discussion → Methods（或 venue 规定）。
- [ ] 贡献以叙述呈现，无 ML 式 bullet contribution list。
- [ ] 时态：Results 过去时；Methods 过去时/被动可接受；Discussion 现在时解读。
- [ ] 避免 novel/new/first 等夸大词；受控的局限性讨论；临床/生物学意义明确。
- [ ] 引用样式：Vancouver 编号（Nature/Cell/PLOS/医学）或作者-年份（Bioinformatics/eLife 等）；期刊名缩写；含文章标题与 DOI；核对引文真实性与是否 preprinted。
- [ ] 图表：多面板标号规则、scale bar、凝胶 marker、误差棒/统计标注/n 在图注、色弱友好、字体 Arial/Helvetica 5–7 pt（Nature）或按期刊、线图矢量/高分辨率、宽度按栏宽。
- [ ] Extended Data / Supplementary / Supporting Information 命名与正文引用一致。

## 4. 与原始指南的覆盖关系（Venue Override）

| 原始指南条目 | 本 profile 下处理 |
|---|---|
| S.1 Abstract 15–17 行 | **不适用**；改用 venue 摘要词数/结构化要求 |
| S.6 Related Work 放 conclusion 前 | **不适用**；生物医学期刊通常无独立 Related Work，相关工作融入 Introduction/Discussion |
| S.7 Related Work 2–3 段 | **不适用**（除 Bioinformatics 等计算类可保留简短相关工作） |
| S.9/S.10 章节标题与 subsubsection | 保留通用精神，但章节结构以 venue 为准（Results/Discussion/Methods） |
| G.2 2–3 句贡献说明 + 贡献列表 | 保留“贡献清晰”，但**不要求 bullet 列表**；可放在 Abstract 末句/Discussion 首段 |
| Figure 1 teaser / 核心图占整行 | 作为风格建议保留，不强制；生物医学图更强调多面板与统计标注 |
| Figure Guide 字体/矢量/配色/表格无竖线 | **适用**（与 Nature/Cell 要求一致：Arial/Helvetica、色弱友好、无多余装饰） |
| Figure Guide “Y 轴整数刻度 / 淡网格 / 宽略大于高” | 作为可读性建议保留；生物医学统计图（box/violin/dot）另按数据分布选择 |
| C.5 `\citet`/`\citep`、C.6 会议 4 字母缩写 | **不适用**于多数生物医学期刊（Vancouver 编号上标 / 作者-年份文本引用，期刊名缩写） |
| C.3 60+ 参考文献 | 不适用；Nature/Cell 主文常 30–50 篇，Methods 可更多；以 venue 为准 |
| C.2 每条引用核实 | **强适用**（生物医学尤其反对引文造假/错引） |
| C.10 引用颜色柔和 | 适用（预印本/LaTeX 版式） |
| L.1–L.10、F.1–F.7 语言与格式一致性 | 适用；补充生物医学术语规范（基因/蛋白斜体、物种拉丁名斜体等按领域惯例） |
| AP.1–AP.8 附录标准 | 适用（对应 Supplementary / Extended Data / Supporting Information） |
| D.1–D.6 传播 | 部分适用：D.1 代码发布、D.4 blog/项目页、D.5 视频可用；但须遵守期刊 embargo/press 政策；Twitter thread 不是主渠道 |
| SUB.1–SUB.4 投稿 | 部分不适用（页数填充 SUB.1 不适用）；SUB.2 摘要同步、SUB.3 去批注仍适用 |

## 5. 本 profile 特有规则编号（VENUE.BIO.*）

- **VENUE.BIO.1** 摘要符合 venue 类型、词数与结构化要求；与正文一致。
- **VENUE.BIO.2** 正文字数、display items 数量符合 venue 限制；Methods 位置符合 venue。
- **VENUE.BIO.3** 章节顺序为 IMRAD 或 venue 规定的 Results-first；Results 与 Discussion 分离（除非 venue 允许合并）。
- **VENUE.BIO.4** 统计报告完整：精确 n、重复类型、误差棒/中心趋势定义、检验名称/单双侧/多重比较、精确 P 值、效应量/CI、随机化/盲法/纳入排除/样本量依据。
- **VENUE.BIO.5** 图注含 scale bar、误差棒定义、统计检验、n；显微/凝胶图有 scale bar/marker；面板标号符合 venue；色弱友好。
- **VENUE.BIO.6** Data Availability Statement 完整（仓库/accession/DOI）。
- **VENUE.BIO.7** Code Availability 完整（仓库/版本/license/说明）。
- **VENUE.BIO.8** 伦理声明完整（IRB/IACUC、知情同意、临床试验注册号）。
- **VENUE.BIO.9** Reporting guideline 对应（CONSORT/STROBE/PRISMA/ARRIVE/STARD/TRIPOD/COREQ）及 checklist/flow diagram。
- **VENUE.BIO.10** Key Resources Table / RRID（Cell Press 等）完整。
- **VENUE.BIO.11** 必备声明：Author Contributions、Competing Interests、Funding、Acknowledgements；Nature 系 Reporting Summary；LLM 声明。
- **VENUE.BIO.12** Author Summary / Highlights / Graphical Abstract / Keywords（按 venue）。
- **VENUE.BIO.13** 引用格式符合 venue（Vancouver 编号或作者-年份/SCIMED）；期刊名缩写、含标题/DOI；引用数量与相关性符合。
- **VENUE.BIO.14** 语气克制，避免 novel/new/first 等夸大词；结论有统计与生物学意义支撑。
- **VENUE.BIO.15** 数据/代码/材料可用性与补充材料（Supplementary / Extended Data / Supporting Information）命名、引用一致。
- **VENUE.BIO.16** 生物医学会议（MICCAI/ISMB/RECOMB）按对应 proceedings 模板、页数、双盲/匿名与格式要求。
