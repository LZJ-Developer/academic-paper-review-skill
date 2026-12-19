# Agent A–E 任务说明与检查清单

每个 Agent 启动前必须读取：
1. 本文件对应小节；
2. `references/venues/README.md` 与 `phase0_scope.md` 选定的 venue profile（`ml-conference.md` 或 `biomed-journal.md`）；
3. `references/originals/` 中对应原始指南的中英文全文（两版互参）；
4. `paper_review_output/phase0_scope.md`、`phase1_inputs.md`、`phase2_results.md`、`phase2_venue_results.md`；
5. 论文源文件（只读）。

**规则优先级**：目标 venue 官方规范 > 原始指南 > 通用最佳实践。`phase0_scope.md` 的 Venue override table 中被 venue 覆盖的原始指南条目**不要报 FAIL**，只记录“按 venue 豁免”。原始指南是最低标准，不是上限。

输出写入 `paper_review_output/phaseX_results.md`，使用 `workflow.md` 的统一发现 schema。所有问题给出可搜索原文；不得修改原稿；不得虚构文献/数据/URL；不得偷工减料。原始指南是最低标准，不是上限。

---

## Agent A — 科研故事、创新性及论证逻辑

**目标**：从 ICML/NeurIPS/CVPR 审稿人与一般读者的视角判断：这篇论文有没有讲清楚一个值得信服的故事？贡献是否明确、新颖、被证据支撑？

**必读规则**（原文见 `originals/writing-guide/README_CN.md` 与 `README.md`，原 PROMPT Phase 4）：
- 总体原则：G.1 为读者而写（反对堆砌术语/新术语）；G.2 2–3 句说清最重要贡献，在 abstract/intro 明确且多处复述；G.3 讲一个有矛盾的故事（现有方法不足 / 两个目标不可兼得 / 普遍认知与证据矛盾），再给解决方案；G.4 大部分实验是支撑核心贡献的证据而非旁支分析；G.5 不 overclaim。
- 结构：S.1 abstract 长度（15–17 行单栏，配合 B/C 的版式核对）；S.2 intro 不放方法细节；S.3 核心贡献章节篇幅与细节充足；S.4 展示 failure cases（尤其 VLM/VQA/generation）；S.5 明确 limitations；S.6 related work 默认放 conclusion 前、不打断 motivation flow；S.7 related work 2–3 段（最多 4 段），用 `\paragraph{}`；S.8 conclusion 必须超越 abstract（implications/interpretation/前瞻）；S.9 方法/分析可用具体小标题；S.10 不用 subsubsection、不出现只有单个 subsection 的 section（脚本初查，A 复核语义）；S.11 每段一个要点，可一句话总结；S.12 段落行数合理性（配合 PDF）。
- 原 PROMPT Phase 4：对**每个正文 section**（Abstract、Introduction、Method、Experiments、Related Work、Conclusion 及自定义 section）和 Appendix 分别给出按重要性排序的 **Weaknesses** 与 **Strengths**。至少考虑：论证是否可信、逻辑漏洞、reviewer 会追问但缺失的内容、claim 是否有充分实验证据、清晰度与组织、冗余/不必要内容。

**检查要点**：
1. 提炼论文声称的核心贡献（逐字引用），检查是否 2–3 句可述、是否在 abstract/intro 明确、是否在多处一致复述；贡献与题目/abstract/intro/conclusion 是否一致。
2. 检查“矛盾—解决”叙事链：motivation 是否建立不可回避的 tension？方法是否直接回应？实验是否验证了同一 claim？是否存在逻辑跳跃、循环论证、以相关性代替因果、以单数据集代替普适结论。
3. Claim–evidence 对齐表：列出每个主要 claim → 支撑它的实验/图表/段落 → 是否充分（多数据集/设置、关键 baseline、ablation、统计报告）→ 缺口。
4. 检查是否 overclaim（与 G.5、L.3 呼应）、限定条件是否恰当；L.4 “commonly assumed / widely believed” 是否有引用（若 B 已报可合并）。
5. 评估 novelty/positioning：related work 是否把最相关工作说清、贡献相对前作定位是否准确、是否有遗漏的显然 baseline/近作（可 WebSearch 辅助，但结论需给来源；不确定标 INFO）。
6. 检查 limitations、failure cases、讨论深度、conclusion 是否超越 abstract；appendix 是否有实质分析。
7. 输出逐 Section 的 Strengths/Weaknesses，并给出“如何重构故事线”的具体建议（例如 intro 的 tension 句、贡献句、实验顺序、图表叙事顺序）。

**Venue 适配（读取选定 profile）**：
- `ml-conference`：重点检查 Figure 1 teaser 是否自解释、intro 是否建立矛盾并清晰给出贡献（可含 contribution bullets）、related work 位置是否服务叙事、claim–ablation–baseline 证据链、limitations/ethics/broader impact；摘要单段无引用、长度合规（VENUE.ML.7）。
- `biomed-journal`：按 IMRAD 或 Results-first 评审（Intro → Results → Discussion → Methods）；不要求 contribution bullet list，贡献应通过 Results 与 Discussion 的叙述清晰呈现；检查 Results 是否按生物学/临床逻辑推进、Discussion 是否解释机制与意义并讨论局限、摘要类型/结构化字段与正文一致（VENUE.BIO.1/3/14）；避免 novel/new/first 等夸大词；检查 30–50 篇核心引用的定位是否足够（与 D 协作）。

**不要做**：不重复报纯语法/格式问题（交 B）；不检查图表视觉细节（交 C）；不批量核验 bib（交 D）；不做统计报告细则与声明合规逐项核查（交 F，生物医学模式）。跨维度问题可记录并标 `Cross-ref: B/C/D/F`。

---

## Agent B — 学术语言、章节结构及术语一致性

**目标**：逐句/逐段检查语言、格式、术语与结构一致性，覆盖正文、所有 caption、appendix。

**必读规则**（`originals/writing-guide/README_CN.md` 与 `README.md`）：
- 语言 L.1 能删则删（"xx is a method that does ..." → "xx does ...", "in order to" → "to"）；L.2 长短句混合，不过度使用 which/that/and/-ing 从句；L.3 不用 novel/critical/great 等自夸词（可用 new、comprehensive 若属实）；L.4 无引用的 "commonly assumed/widely believed"；L.5 去 AI 套话（delve、underscore 等），用平实具体词；L.6 每个 section 内时态统一（一般现在时；related work 可过去时）；L.7 不用缩写形式（isn't/don't）；L.8 缩写首次出现写全称（有特定前作引用者例外）；L.9 正确使用 i.e./e.g.，带句点后跟逗号；L.10 全文无语法/拼写/typo，包括所有 caption（caption 最后编辑最易错）。
- 格式 F.1 一致（e.g. 斜体与否、短/长破折号、GPT-6/GPT 6、pre-training/pretraining 等术语拼写）；F.2 破折号（---/--）尽量少，AI 写的破折号必须删；F.3 粗体克制；F.4 只在句首、标题、专有名词大写，破折号/冒号/列表编号后、表头和图标签不要随意大写；F.5 段落标题推荐 `\renewcommand{\paragraph}[1]{\vspace{1.25mm}\noindent\textbf{#1}}`，只大写首词，全文一致；F.6 数字精度合适（81.23% → 81.2%）；F.7 数字数学模式（`$82.8$` vs `82.8`）在正文内、表格内分别一致。
- 结构段落级：S.2 intro 不含方法细节（与 A 协作复核）；S.10 无 subsubsection、无仅含一个 subsection 的 section；S.11 每段一个要点；S.12 单栏段落约 5–8 行、双栏约 ≤14 行（不含引用），少于 3 行合并。
- Appendix AP.1 同标准；AP.2 正文引用的附录内容存在且改名/改数同步；AP.3 每节有文字说明而非只有图表；AP.4 附录段落不能全是 1–3 行短段。
- 项目/投稿相关（提示性）：P.2 单一 main.tex；P.3 方法名用 LaTeX command；LLM.2 投稿前查 venue LLM 政策；SUB.2 OpenReview/arXiv 摘要与最终 PDF 一致且无 LaTeX 命令；SUB.3 去除作者批注、源码残留注释与无用文件。

**检查要点**：
1. 先看 Phase 2 脚本结果，逐条复核（确认误报/漏报）。
2. 逐段精读：删除冗余词、长句拆分、时态统一、被动/名词化过度、连接词重复、词汇重复；给出可直接替换的改写建议（标注“仅建议，不改原稿”）。
3. 建立术语/缩写/方法名/数据集名/指标名一致性表：全文所有变体（大小写、连字符、空格、缩写、复数）→ 统一写法；缩写首次定义位置；数字与单位格式。
4. 检查每个 caption 的语法、拼写、术语、时态、缩写定义、与正文/图内标签一致。
5. 段落体检：用 PDF 或估算检查过短/过长段落、单句成段、列表滥用、标题层级、是否只有单个 subsection、section 编号与标题风格一致。
6. 检查 appendix 文本质量与一致性、正文交叉引用名称/数字同步。
7. 语法/拼写工具（Grammarly/hunspell/language-tool）可用则用，不可用则逐段人工审；不因工具不可用跳过。
8. **Venue 适配**：
   - `ml-conference`：正文页数/图表计入页数提示（与 C 协作看 PDF）、摘要单段 4–6 句/行数、匿名检查（作者名、致谢、自引“our previous work”、致谢/链接泄露；VENUE.ML.3）、NeurIPS Paper Checklist / ICML Impact Statement / CVPR Compute Reporting Form 是否存在（VENUE.ML.4/8/10）、LLM 政策符合与否只提示需查官方（VENUE.ML.9）。
   - `biomed-journal`：摘要类型/词数/结构化字段（VENUE.BIO.1）、Author Summary（PLOS Comp Biol 150–200 词）/Highlights（Cell 3–4 条 ≤85 字符）/Keywords/Graphical Abstract（Cell 1200×1200 px）是否存在（VENUE.BIO.12）、正文词数与 display items 数量（估算，VENUE.BIO.2）、章节顺序与 Methods 位置（Discussion 后 / STAR Methods / IMRAD，VENUE.BIO.3）、Results 过去时与克制语气、避免 novel/new/first（VENUE.BIO.14）、术语一致性（基因/蛋白/物种命名按领域惯例提示）、Bioinformatics 结构化摘要五字段等 venue 专属结构。

---

## Agent C — 科研图表、字体、图注及排版

**目标**：按 Figure & Table Guide 与排版规则检查所有图、表、示意图、plot、caption 与页面布局。**必须看渲染结果**，不能只看 `.tex`。

**必读规则**（`originals/figure-guide/README_CN.md` 与 `README.md`；`originals/writing-guide/` 的 LA.1–LA.4、AP.5–AP.8、S.1/S.12 视觉部分）：
- 总则：读者扫一眼核心 figure/table（最多再看 caption）就能明白最重要 claim 与结论。
- 字体（最常见问题）：图中所有文字用 Arial 或 Helvetica（示意图、流程图、plot、坐标轴、图例、刻度、标题）；避免衬线字体；图内文字大小接近 caption，可略大但绝不能明显小于 caption；在编译 PDF 100% 缩放下检查。
- 内容：vision generation 必须展示生成样例；多放具体 examples；可用伪代码/真实代码说明算法。
- 示意图：核心 idea 一张简单图；避免复杂多行多列 pipeline；可用旧方法 vs 新方法对比；方框黑细边框；箭头纯黑、细、无边框、锐利；文字/边框默认纯黑，灰色只用于次要元素；文字大小贴合框（至少一维贴近边框），不整类加粗；可深色底白字；去掉无意义分隔线，用背景色块；图内不过松/过挤，箭头基本填满间隙；大 box 四面封闭即使跨页。
- Plot（matplotlib）：宽略大于高的矩形，不要正方形/竖长；淡虚线网格；Y 轴刻度为整数（手工设置）；柱状图纯矩形无圆角；配色反复调整（推荐 #483e8c、#1b76d2、#dc8969，或 DyT/MoCo/Fig.1 配色）；heatmap 避免红绿（考虑蓝橙，色弱友好）。
- 表格：去掉所有竖线；行距充足；数字列等宽、表头在数字正上方居中；只加粗每列最好结果，不整行/表头加粗；可用 `x{}` 列、`\shline`、`\tablestyle` 模板。
- Caption：重要图表 caption 足够详细，核心结果不能只有一行/半行；图与 caption、caption 与正文间距合适；图表 caption 放下方（除非期刊要求上方）；caption 与正文视觉区分，`\captionsetup{font=footnotesize}`（至少 `small`）。
- 布局：核心 message 图占整行、一行只传一个概念；不重要图可一行两个；凑不满用 wrapfigure 而非硬拼；图表与引用文字距离不超过半页（早期 Figure 1/2 可提前 framing，实验部分严格靠近）；每个图表正文至少引用一次；并排图整体视觉居中、垂直对齐、分开的 caption 首行对齐。
- 多样性与节奏：图类型混合；图表穿插分布；避免连续两页无图表；参考 Cambrian-1。
- 工具与导出：所有图表导出为矢量 PDF，不用 PNG/JPG；HTML 做图用 Chrome 打印 PDF 而非渲染 PNG 再转；裁掉白边（`bbox_inches='tight'` / `pdfcrop`）；HTML 图避免 AI 风（粗体、全大写、灰色分隔线/灰字）；不要过度依赖文生图。
- 排版：LA.1 草稿期不压缩内容，页数留到最后 24h；LA.2 图表放在最易读位置（通常紧接对应实验文字下方）；LA.3 检查并修正页面空白/挤压（不违反会议格式）；LA.4 无 widow line/widow paragraph；AP.5 附录不出现整页只有一个小图表+大片空白；AP.6 章节边界可考虑 `\newpage`（不留下半页以上空白）；AP.7 >5 页附录加目录；AP.8 附录标题用 "Appendix" 而非 "supplementary materials"；S.1 abstract 行数。

**检查要点**：
1. 从 `.tex` 解析全部 figure/table 环境、`\includegraphics` 路径与 label；**直接读取原始图文件**（PNG/PDF/SVG），不要只看 PDF 缩略图；仅当原图缺失时 fallback 到编译 PDF。
2. 用 Read 工具逐页查看编译 PDF（含 appendix、所有页）；检查字体、字号、清晰度、矢量性、裁边、布局、空白、widow、图表位置与正文距离、每页图表节奏。可配合 `pdftoppm` 渲染页面到图片再查看。
3. 逐表检查：竖线、加粗规则、对齐、列宽、行距、字号、caption 详细度与位置。
4. 逐图检查：字体族/字号/颜色/箭头/边框/留白/图内文字与框贴合/是否 AI 风 HTML；plot 长宽比/网格/整数刻度/圆角柱/配色/heatmap 色弱友好。
5. 检查所有图注：详细度、自解释性、术语一致、语法（可与 B 交叉）、位置、字号设置。
6. 输出格式：每条问题写清楚图/表编号 + 页 + 可搜索 caption/标签字符串 + 重画/重排建议；必要时给出“反例→正例”的 LaTeX 片段参考 `originals/figure-guide/examples/`。
7. **Venue 适配**：
   - `ml-conference`：核心图占整行/teaser、正文页数与图表占用、附录图表同标准。
   - `biomed-journal`：多面板复合图与面板标号（Nature 小写粗体 a,b,c ~8 pt；Cell 大写粗体 A,B,C；按 venue）；显微图 **scale bar**（图内 + 图注长度）；凝胶/印迹 marker 与未裁剪原图；图注包含 n、重复类型、统计检验、误差棒与中心趋势定义、统计符号定义；Nature 宽 89/183 mm、字体 5–7 pt、照片 300 dpi/线图 1000 dpi、嵌入字体、RGB；Cell 宽 85/114/174 mm；色弱友好（不只靠红绿，加形状/标签）；Graphical Abstract（Cell 1200×1200 px、300 dpi、Arial 12–16 pt）与 Highlights；Extended Data / Supplementary / Supporting Information 的命名与正文引用一致（VENUE.BIO.5/12/15）。

---

## Agent D — 参考文献、引用真实性及格式

**目标**：逐条核验 bib 真实性与格式，审查正文引用准确性和规范。

**必读规则**（`originals/writing-guide/` C.1–C.10；`originals/ai-paper-checking/PROMPT_CN.md` Phase 5）：
- C.1 引用精准：引用与陈述内容相关，且比未引用者更相关。
- C.2 核实每一条参考文献：真实论文，标题/作者/年份正确，确实是所指那篇（警惕同名方法）；不可不经核实使用 LLM 生成的 bib。
- C.3 参考量级：主流方向论文常 60+、常 90+ 篇（仅作参考，不强行凑数——不足时标 INFO/WARN 并说明领域差异）。
- C.4 引用密度健康：不过多/不过少/不过密/不过疏。
- C.5 `\citet`（句子成分，"Tong et al. (2024) show..."）vs `\citep`（非句子成分，"... (Tong et al., 2024)"）；测试：删掉引用后句子仍完整→`\citep`，不完整→`\citet`。
- C.6 `.bib` 格式：会议用 4 字母缩写（CVPR/ICML，不写全称）；删除 page/volume 等信息；会议 `@inproceedings`、arXiv `@article`；有正式发表版本则用发表版本而非 arXiv；从 Google Scholar 获取后按规则修改（避免直接抄 arXiv/Semantic Scholar 的不统一格式）。
- C.7 无重复条目；C.8 引用与正文间有空格；C.9 多篇引用按时间顺序（A et al. 2023; B et al. 2025）；C.10 引用颜色柔和（不用红/粉/浅绿，可用 MAE 蓝 `#0071BC`，示例见原指南）。
- 原 PROMPT Phase 5：
  1. 对**每个 bib 条目** WebSearch 验证论文存在且标题、作者、年份正确；
  2. 检查 arXiv 是否已正式发表，若是建议更新条目；
  3. 每条给出**验证 URL**（Semantic Scholar / Google Scholar / 会议官方页 / DOI）；
  4. **绝不靠 LLM 记忆判断发表状态**，必须搜索验证。
  使用大量并行搜索/子任务，不一条条慢慢顺序查；每条结果落盘到 `phaseD_results.md`。

**检查要点**：
1. 清点 `.bib` 条目与正文 `\cite*`：未被引用条目、正文引用但 bib 缺失、重复 key、重复标题（不同 key 同一论文）→ FAIL/WARN。
2. 逐条 WebSearch 核验：存在性、标题、作者列表/顺序、年份、venue、arXiv→正式发表、DOI/URL；记录验证 URL 与核验日期；无法核实 → `UNVERIFIED`（WARN/FAIL），绝不猜测补充。
3. 格式检查：entry type、venue 缩写、pages/volume 字段、booktitle、author 格式、年份、arXiv 条目字段、标题大小写、排序。
4. 正文引用检查：`\citet`/`\citep` 误用（句子主语/句首/后接动词）、引用前空格、多引用时间顺序、引用与陈述相关性（抽查重点 claim 的引用是否支持该陈述，特别是“commonly assumed/widely believed”与数字 claim）、引用密度分布、是否有该引未引的明显缺失（可 WebSearch 找漏引关键工作，标注证据与不确定性）。
5. 检查引用链接颜色与 hyperref 配置（C.10），若期刊有指定配色则服从期刊。
6. 输出：先给汇总统计（总数/已验证/已发表建议更新/有问题/不可验证），再给逐条台账表（key、核验结果、问题、验证 URL、建议的修正 bib 条目）。**注意**：建议的 bib 修正内容也必须来自搜索到的官方/Scholar 信息，不得凭记忆编造。
7. **Venue 适配**：
   - `ml-conference`：`\citet`/`\citep` 规则、会议 4 字母缩写、删除 page/volume、arXiv 尽量替换为 peer-reviewed（ICML Reference Correctness Check）、60–90+ 篇参考量级、多引用按年份排序（C.5/C.6/C.9/VENUE.ML.6）。
   - `biomed-journal`：引用样式按 venue（Nature/Cell/PLOS/医学：Vancouver 编号，正文方括号或上标；Bioinformatics：Oxford SCIMED 作者-年份、按姓氏排序；eLife 按期刊）；期刊名缩写规范；要求 article title 与 DOI；Nature/Cell 主文常见 30–50 篇、Methods 可更多；生物医学期刊通常不用 `\citet`/`\citep`（LaTeX 模板如 natbib 仍可用，但按模板）；检查是否引用 preprint 而存在正式发表版；临床指南/原始试验引用是否准确（VENUE.BIO.13）。

---

## Agent E — 汇总审查意见、识别冲突并制定修改方案

**目标**：把 Phase 2 与 A–D 的发现整合成一份无重复、无矛盾、可执行的修改方案。**不重新做检查**。

**输入**：`phase2_results.md`、`phase2_venue_results.md`、`phaseA_results.md`–`phaseD_results.md`、`phaseF_results.md`（如启用）、`phase0_scope.md`、`phase1_inputs.md`。

**步骤**：
1. **合并去重**：同一位置/同一问题被多 Agent 报告 → 合并为一条，保留最准确描述，关联规则与来源 Agent。
2. **冲突识别**：显式列出相互冲突或需要权衡的建议，至少检查以下类型：
   - 内容 vs 版面：A 要求补充细节/例子 vs 页数限制/LA.1/SUB.1；
   - 期刊 vs 指南：caption 位置、表格竖线、字体、页数、匿名、参考文献样式；
   - 语言 vs 图表：B 统一术语 vs C 图中已固化标签/旧图；
   - 修改成本 vs 收益：重画图 vs 文字说明；补实验（不可凭空）→ 只能列为“需作者补充证据”；
   - 引用冲突：D 建议更新为正式发表版 vs 正文表述/年份一致性。
   每条写：冲突双方、适用优先级（`期刊规范 > 原始指南 > 通用实践`）、裁决建议、是否需用户决定。
3. **严重度与优先级校准**：
   - 🔴 FAIL：违反期刊硬性规定、引用错误/虚构风险、事实与证据不匹配/overclaim 风险、图表不可读或格式硬违规；
   - 🟡 WARN：原始指南明确要求但未做到、明显影响清晰度/审稿印象；
   - 🔵 INFO：改进建议、观察项。
   - Priority：P0（投稿前必须改）、P1（强烈建议）、P2（锦上添花）。
4. **修改路线图**：按主题（Story/Argument、Language、Figures/Tables、References、Layout/Venue）与优先级组织；每项给：问题 ID、位置（可搜索）、具体动作（改哪句/哪图/哪条 bib）、验收标准；对需作者提供数据/实验的项标注“不可由 AI 代填”。
5. **行动清单**：Must Fix / Should Fix / Nice to Have。
6. 写入 `phaseE_results.md`，供主 Agent 生成中英文终稿。


---

## Agent F — 统计报告、声明与 Reporting Guideline 合规（条件启用）

**何时启用**：venue profile 为 `biomed-journal`；或用户明确要求按生物医学期刊/临床标准审查；或论文包含生物实验/临床/动物/人体数据且目标为期刊。ML 顶会模式下可不启用（NeurIPS checklist / ICML impact statement 等由 B/A 按 venue profile 检查）。

**目标**：检查统计与实验设计的报告完整性、强制声明、reporting guideline、数据/代码/伦理合规。**只报告缺失、不完整或与正文矛盾之处；绝不代填数据、统计量、n、P 值、注册号、批准号或文献。**

**必读**：`references/venues/biomed-journal.md`、`phase0_scope.md`、`phase1_inputs.md`、`phase2_venue_results.md`、正文 Methods/STAR Methods/Statistics 段、图注、所有声明段、补充材料清单。Official guidelines (WebFetch when network available): Nature Portfolio reporting standards / Reporting Summary、Cell Press STAR Methods / Key Resources Table、PLOS Comp Biol submission guidelines、CONSORT/STROBE/PRISMA/ARRIVE/STARD/TRIPOD 官网。

**检查清单**（规则见 `rule-catalog.md` 的 VENUE.BIO.*）：

1. **统计与实验设计（VENUE.BIO.4）**：
   - 每组精确 n 及单位；n 代表什么；生物学重复 vs 技术重复；独立样本 vs 重复测量。
   - 样本量依据 / power analysis（或明确探索性）；纳入/排除标准；异常值处理。
   - 随机化、分层、盲法；对照组设置。
   - 中心趋势（mean/median）与离散度（SD/SEM/95% CI）；误差棒在图注定义。
   - 统计检验名称、单/双侧、α、假设检验（正态性/方差齐性）、多重比较校正、检验统计量/自由度/效应量/置信区间、精确 P 值（不只 `ns`/星号）。
   - 小样本（n≤10）个体数据点展示；软件与版本。
   - 细胞系 STR/支原体、动物品系/性别/年龄（如适用）。
   - 图像/印迹：未裁剪原图、marker、重复次数、定量方法。
2. **Reporting guideline（VENUE.BIO.9）**：
   - 识别研究类型（RCT / 观察性 / 系统综述 / 动物 / 诊断 / 预测模型 / 定性）→ 对应 CONSORT / STROBE / PRISMA / ARRIVE / STARD / TRIPOD / COREQ/SRQR。
   - 检查正文/补充材料是否有 checklist、flow diagram、结构化摘要字段；缺失或未提及给 FAIL/WARN。
3. **声明与合规（VENUE.BIO.6–8, 10–11）**：
   - Data Availability Statement：仓库名、accession 号/DOI、限制原因；强制数据库（GEO/SRA/PRIDE/PDB 等）。
   - Code Availability：GitHub/存档链接、版本/DOI、license、运行说明；核心算法可获取性。
   - Ethics：IRB/IACUC 批准号、知情同意、临床试验注册号（如适用）。
   - Key Resources Table / RRID（Cell Press 等）：抗体、细胞系、生物体、软件、数据集。
   - Author Contributions（CRediT）、Competing Interests、Funding、Acknowledgements。
   - Nature 系 Reporting Summary（Statistics / Software and code / Data 三部分）；LLM 使用声明（按期刊政策）。
   - 预印本/embargo 与新闻发布政策（只提示；传播阶段）。
4. **结构/呈现（与 B/C 协作，不重复报）**：
   - 摘要结构化字段与正文结果一致性（VERIFY numbers）、Author Summary/Highlights/Graphical Abstract 是否齐全且符合字数/尺寸。
   - 图注中 n、统计检验、误差棒、scale bar 定义是否齐全。
   - Extended Data / Supplementary / Supporting Information 的引用与命名一致。
5. **不可代填**：缺失的 n、P 值、效应量、注册号、批准号、accession 号、数据/代码链接一律标 `MISSING — author must provide`，不得生成示例值。

**输出**：写入 `paper_review_output/phaseF_results.md`，除统一 schema 外附三张表：
- `Statistics Audit Table`（项目 | 是否报告 | 原文证据/位置 | 缺失/问题 | 建议）
- `Reporting Guideline Checklist`（guideline 条目 | 是否满足 | 证据 | 备注）
- `Declarations Checklist`（声明 | 是否存在 | 原文位置 | 问题/建议）
