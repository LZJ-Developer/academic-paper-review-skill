# 规则编号总表（Rule Catalog）

来源缩写：
- **WG** = `originals/writing-guide/README_CN.md` / `README.md`（Zhuang Liu Lab Writing Guide）
- **FG** = `originals/figure-guide/README_CN.md` / `README.md`（Zhuang Liu Lab Figure & Table Guide）
- **PC** = `originals/ai-paper-checking/PROMPT_CN.md` / `PROMPT.md`（Paper Checking Meta Prompt）

“Script” = `scripts/static_checks.py` 有初筛检查；“LLM” = 需 Agent 语义/视觉判断；“Visual” = 需看渲染 PDF/原图。原始指南全文为准，本表只做索引，不替代原文。

## Writing Guide（WG）

| ID | 规则摘要 | 检查方式 | Agent |
|---|---|---|---|
| G.1 | 为读者写作；非绝对必要不用术语/新术语 | LLM | A |
| G.2 | 2–3 句说清最重要贡献，abstract/intro 明确并多处复述 | LLM | A |
| G.3 | 讲一个有矛盾的故事：建立 tension 再给解决方案 | LLM | A |
| G.4 | 大部分实验是支撑核心贡献的证据，不是旁支分析 | LLM | A |
| G.5 | 不 overclaim，不确定时倾向严谨、加限定条件 | LLM | A |
| S.1 | Abstract ≤15–17 行（单栏） | Script(估算)+Visual | A/C |
| S.2 | Introduction 不放方法层面细节 | LLM | A/B |
| S.3 | 核心贡献章节篇幅与细节充足 | LLM | A |
| S.4 | 展示 failure cases（尤其 VLM/VQA/generation） | LLM | A |
| S.5 | 明确讨论 limitations | LLM | A |
| S.6 | Related work 默认放 conclusion 前，不打断叙事 | LLM | A |
| S.7 | Related work 2–3 段（最多 4 段），用 `\paragraph{}` | Script(段数)+LLM | A |
| S.8 | Conclusion 必须超越 abstract（implications/interpretation/前瞻） | LLM | A |
| S.9 | 方法/分析可用简短具体标题 | LLM | A |
| S.10 | 不用 subsubsection；不出现只有单个 subsection 的 section | Script+LLM | A/B |
| S.11 | 每段一个要点，可一句话总结 | LLM | A/B |
| S.12 | 段落 5–8 行（单栏）/ ≤14 行（双栏），<3 行合并 | Script(估算)+Visual | B/C |
| L.1 | 能删则删、能短则短 | LLM | B |
| L.2 | 长短句混合；不过度 which/that/and/-ing | LLM | B |
| L.3 | 不用 novel/critical/great 等自夸词 | Script+LLM | B |
| L.4 | “commonly assumed/widely believed” 必须有引用 | Script(短语)+LLM | B/A |
| L.5 | 避免 AI 套话（delve、underscore 等） | Script+LLM | B |
| L.6 | 每个 section 内时态统一（一般现在时；related work 可过去时） | LLM | B |
| L.7 | 不用缩写形式（isn't/don't） | Script | B |
| L.8 | 缩写首次出现写全称 | Script(启发式)+LLM | B |
| L.9 | 正确用 i.e./e.g.，带句点后跟逗号 | Script+LLM | B |
| L.10 | 无语法/拼写/typo，包括所有 caption | Script(重复词等)+LLM | B |
| F.1 | 全文一致（e.g. 斜体、破折号、拼写如 pre-training/pretraining） | Script(局部)+LLM | B |
| F.2 | 破折号（---/--）不超过少量；AI 写的删除 | Script+LLM | B |
| F.3 | 粗体克制 | Script(计数)+LLM | B |
| F.4 | 只在必要处大写首字母（句首/标题/专有名词） | LLM | B |
| F.5 | 段落标题格式统一，仅首词大写 | Script(检测 `\paragraph` 定义)+LLM | B |
| F.6 | 数字精度合适（避免 81.23%） | Script | B |
| F.7 | 数字数学模式（`$..$` vs 纯文本）分别全文一致 | Script | B |
| LA.1 | 草稿期不为页数压缩内容，页数留到最后 24h | LLM/Visual | C |
| LA.2 | 图表放在最易读位置（通常紧跟对应文字下方） | Visual | C |
| LA.3 | 检查并修正自动排版产生的空白/挤压（不违规） | Visual | C |
| LA.4 | 无 widow line / widow paragraph | Visual | C |
| C.1 | 引用精准且比未引者更相关 | LLM+Web | D |
| C.2 | 逐条核实参考文献真实性（标题/作者/年份/指代正确） | LLM+Web | D |
| C.3 | 引用量级参考（主流方向常 60+/90+，不作硬门槛） | Script(计数)+LLM | D |
| C.4 | 引用密度健康、分布均匀 | Script+LLM | D |
| C.5 | `\citet` vs `\citep` 正确使用 | Script(启发式)+LLM | D |
| C.6 | `.bib` 格式：4 字母会议缩写、删 page/volume、inproceedings/article、优先发表版、Scholar 来源 | Script+LLM+Web | D |
| C.7 | 无重复参考文献条目 | Script | D |
| C.8 | 引用与正文间有空格 | Script | D |
| C.9 | 多篇引用按时间顺序 | Script+LLM | D |
| C.10 | 引用颜色柔和（非红/粉/浅绿，如 #0071BC） | Script(检测配置)+LLM | D |
| AP.1 | Appendix 同写作与排版标准 | LLM/Visual | B/C |
| AP.2 | 正文引用的附录内容存在，改数/改名同步 | Script(引用/标签)+LLM | B |
| AP.3 | 每节有文字说明，不只图表 | Script+Visual | C |
| AP.4 | 附录段落不能全是 1–3 行短段 | Script(估算)+Visual | B |
| AP.5 | 不出现一页只有一个小图表+大片空白 | Visual | C |
| AP.6 | section 边界可用 `\newpage` 隔离排版（不留 >半页空白） | Visual | C |
| AP.7 | 附录 >5 页时开头加目录 | Script/Visual | C |
| AP.8 | 附录用 "Appendix" 而非 "supplementary materials" | Script | C |
| P.1–P.5 | 项目设置建议（Dropbox 同步、单一 main.tex、方法名宏、清理旧文件、Grammarly） | Script(P.2)+LLM | B |
| LLM.1–LLM.5 | LLM 使用建议（不直接改文字、查 venue 政策、用 agent 检查、多模型多次、逐段最小修改） | LLM/流程 | 主 Agent |
| SUB.1–SUB.4 | 投稿检查（正文占满页数、摘要同步、去注释/批注、arXiv 备注会议） | Visual+LLM | C/B |
| CR.1–CR.4 | 代码发布（README 命令、元信息、可点击链接、整理结构） | LLM(可选) | A |
| D.1–D.6 | 传播/宣发（GitHub、X thread、LinkedIn、blog/website、5 分钟视频、talks；不炒作） | LLM(可选) | A |

## Figure & Table Guide（FG）

| ID | 规则摘要 | 检查方式 | Agent |
|---|---|---|---|
| FIG.0 | 扫一眼核心图表（最好不读正文）就能懂最重要 claim | LLM/Visual | C |
| FIG.Font.1 | 图中所有文字 Arial/Helvetica，避免衬线字体 | Visual(原图) | C |
| FIG.Font.2 | 图例/标题/刻度/轴标签大小接近 caption，不能明显更小；100% 缩放检查 | Visual | C |
| FIG.Content.1 | vision generation 必须展示生成样例 | LLM/Visual | C |
| FIG.Content.2 | 多放具体 examples（数据样本/环境截图/模型输出） | LLM/Visual | C |
| FIG.Content.3 | 考虑用伪代码/真实代码说明算法 | LLM | C |
| FIG.Diagram.1 | 核心 idea 一张简单图，避免复杂 pipeline 图 | Visual | C |
| FIG.Diagram.2 | 可用旧 vs 新对比展示 idea | Visual | C |
| FIG.Diagram.3 | 方框黑细边框；箭头纯黑、细、无边框、锐利 | Visual | C |
| FIG.Diagram.4 | 文字/边框默认纯黑，灰色仅次要；不要整体灰色 | Visual | C |
| FIG.Diagram.5 | 框内文字大小与框匹配（至少一维贴近边） | Visual | C |
| FIG.Diagram.6 | 示意图文字一般不整类加粗 | Visual | C |
| FIG.Diagram.7 | 可考虑深色底+白字 | Visual | C |
| FIG.Diagram.8 | 去掉无意义分隔线/边框，用背景色块 | Visual | C |
| FIG.Diagram.9 | 内部不过松/过挤，箭头基本填满间隙 | Visual | C |
| FIG.Diagram.10 | 大 box 四面封闭（含跨页） | Visual | C |
| FIG.Plot.1 | 推荐 matplotlib + 模板（刻度/字号/网格/图例） | Visual | C |
| FIG.Plot.2 | 折线/scatter 宽略大于高，不用正方形/竖长 | Visual | C |
| FIG.Plot.3 | 折线图加很淡虚线网格 | Visual | C |
| FIG.Plot.4 | Y 轴刻度必须整数，手动设置 | Script(matplotlib 可选)+Visual | C |
| FIG.Plot.5 | 柱状图纯矩形，无圆角 | Visual | C |
| FIG.Plot.6 | 配色反复调整（推荐 #483e8c/#1b76d2/#dc8969 等） | Visual | C |
| FIG.Plot.7 | Heatmap 避免红绿，考虑蓝橙（色弱友好） | Visual | C |
| FIG.Table.1 | 表格去掉所有竖线 | Script(`|` in tabular)+Visual | C |
| FIG.Table.2 | 行距充足不拥挤 | Visual | C |
| FIG.Table.3 | 数字列等宽、表头在数字正上方居中 | Visual | C |
| FIG.Table.4 | 只加粗每列最好结果，不整行/表头加粗 | Script(部分)+Visual | C |
| FIG.Table.5 | 可用 x 列/`\shline`/`\tablestyle` 模板 | LLM | C |
| FIG.Caption.1 | 重要图表 caption 详细，核心结果不能一行/半行 | LLM/Visual | C |
| FIG.Caption.2 | 图与 caption、caption 与正文间距合适 | Visual | C |
| FIG.Caption.3 | caption 放下方（期刊要求上方时服从期刊） | Script+Visual | C |
| FIG.Caption.4 | caption 与正文视觉区分（footnotesize 至少 small） | Script+Visual | C |
| FIG.Layout.1 | 核心图占整行，一行一个概念；不重要图可两图一行 | Visual | C |
| FIG.Layout.2 | 凑不满用 wrapfigure，不硬拼无关图 | Visual | C |
| FIG.Layout.3 | 图表与引用文字距离 ≤ 半页（早期图可 framing 前移） | Visual | C |
| FIG.Layout.4 | 所有图表正文至少引用一次 | Script+LLM | C |
| FIG.Layout.5 | 并排图整体居中、垂直对齐、caption 首行对齐 | Visual | C |
| FIG.Rhythm.1 | 图表类型多样、大小有变化 | Visual | C |
| FIG.Rhythm.2 | 图表穿插分布有节奏，不连续两页无图表 | Visual | C |
| FIG.Export.1 | 所有图表导出矢量 PDF，不用 PNG/JPG | Script(路径后缀)+Visual | C |
| FIG.Export.2 | HTML 做图须 Chrome 打印矢量 PDF，不渲染 PNG 再转 | Visual/LLM | C |
| FIG.Export.3 | 裁掉白边（bbox_inches='tight' / pdfcrop），充分利用宽度 | Visual/LLM | C |
| FIG.Tool.1 | 流程图可用代码制作并版本管理；不用 Google Slides | LLM | C |
| FIG.Tool.2 | HTML 图避免 AI 风（粗体、全大写、灰色分隔线/文字） | Visual | C |
| FIG.Tool.3 | 不过度依赖文生图模型 | LLM | C |
| FIG.Tool.4 | HTML 设计先并排多个方案再选 | LLM | C |

## Paper Checking Meta Prompt（PC）

| ID | 规则摘要 | 检查方式 | Agent |
|---|---|---|---|
| PC.Conduct.1 | 全量检查不抽样；列全部 FAIL/WARN；caption 语法必查 | 流程 | 全部 |
| PC.Conduct.2 | 每个问题给可 Ctrl+F 的原文搜索串 | 流程 | 全部 |
| PC.Conduct.3 | 每阶段完成立即写文件 | 流程 | 全部 |
| PC.Phase1 | 找主 tex、读全部 tex/bib、缺 PDF 则编译 | 流程 | 主 Agent |
| PC.Phase2 | 读中英文指南全文；规则分 Python/LLM 两组；写并运行 Python 脚本 | 流程 | 主 Agent+Script |
| PC.Phase3 | LLM 全文检查：每批最多 5 条规则并行；读 tex、编译 PDF 每页、原始图；Appendix 同标准 | 流程 | B/C |
| PC.Phase4 | 逐 Section 整体评审（每个 section 单独并行，含 appendix）：Weaknesses/Strengths | 流程 | A |
| PC.Phase5 | 逐 bib WebSearch 核实、查正式发表、给验证 URL、不靠记忆、大并行 | 流程 | D |
| PC.Phase6 | 只合并格式化；严重免责声明；🔴🟡🟢🔵；宽页面 PDF；先英文后独立完整中文 | 流程 | 主 Agent/E |

## Venue Layer（VENUE.*）

选定的 venue profile 在 Phase 0 决定这些规则是否生效；原始指南与 venue 冲突时以 venue 为准并在报告中记录豁免。

### ML 顶会（`venues/ml-conference.md`）

| ID | 规则摘要 | 检查方式 | Agent |
|---|---|---|---|
| VENUE.ML.1 | 正文页数符合当年规定（图表计入；超出页只放参考文献/附录） | Visual/Script(PDF 页数可选) | B/C |
| VENUE.ML.2 | 使用官方 LaTeX 模板，不改边距/字体/行距 | LLM/Script | B |
| VENUE.ML.3 | 双盲：正文/附录/图/视频/代码链接/致谢不泄露身份 | Script(启发式)+LLM | B |
| VENUE.ML.4 | 强制表单完整（NeurIPS Paper Checklist / ICML Impact Statement / CVPR Compute Reporting Form） | Script+LLM | B |
| VENUE.ML.5 | 匿名补充材料同期提交；不用绕过页数/匿名的外部链接 | LLM | B |
| VENUE.ML.6 | 引文真实性；arXiv 条目尽量替换为已发表版（ICML Reference Correctness Check） | Web+LLM | D |
| VENUE.ML.7 | 摘要单段、无引用、长度合规（ICML 建议 4–6 句） | Script(词数/句数)+LLM | B |
| VENUE.ML.8 | 算力/资源披露（如 venue 要求） | LLM | B/F |
| VENUE.ML.9 | 遵守当年 LLM 使用政策并在需要时声明 | LLM/Web | 主 Agent |
| VENUE.ML.10 | 伦理/更广泛影响声明 | LLM | A/F |

### 生物医学期刊（`venues/biomed-journal.md`）

| ID | 规则摘要 | 检查方式 | Agent |
|---|---|---|---|
| VENUE.BIO.1 | 摘要符合 venue 类型/词数/结构化要求，与正文一致 | Script+LLM | B/F |
| VENUE.BIO.2 | 正文字数、display items 数量符合限制；Methods 位置符合 venue | Script(估算)+Visual | B/C |
| VENUE.BIO.3 | 章节顺序 IMRAD 或 Results-first；Results 与 Discussion 分离（除非允许合并） | Script+LLM | B |
| VENUE.BIO.4 | 统计报告完整（n、重复类型、误差棒/中心趋势、检验/单双侧/多重比较、精确 P 值、效应量/CI、随机化/盲法/纳入排除/样本量依据） | Script(关键词)+LLM | F |
| VENUE.BIO.5 | 图注含 scale bar/误差棒定义/统计检验/n；显微与凝胶图规范；面板标号；色弱友好 | Visual+LLM | C |
| VENUE.BIO.6 | Data Availability Statement 完整（仓库/accession/DOI） | Script+LLM | F |
| VENUE.BIO.7 | Code Availability 完整（仓库/版本/license/说明） | Script+LLM | F |
| VENUE.BIO.8 | 伦理声明完整（IRB/IACUC、知情同意、临床试验注册号） | Script+LLM | F |
| VENUE.BIO.9 | Reporting guideline 对应（CONSORT/STROBE/PRISMA/ARRIVE/STARD/TRIPOD/COREQ）及 checklist/flow diagram | Script+LLM+Web | F |
| VENUE.BIO.10 | Key Resources Table / RRID（Cell Press 等）完整 | Script+LLM | F |
| VENUE.BIO.11 | 必备声明：Author Contributions、Competing Interests、Funding、Acknowledgements；Nature Reporting Summary；LLM 声明 | Script+LLM | F |
| VENUE.BIO.12 | Author Summary / Highlights / Graphical Abstract / Keywords（按 venue） | Script+LLM | B/C/F |
| VENUE.BIO.13 | 引用格式符合 venue（Vancouver 编号或作者-年份/SCIMED）；期刊名缩写、标题/DOI；数量与相关性 | Script+LLM+Web | D |
| VENUE.BIO.14 | 语气克制，避免 novel/new/first 等夸大词；结论有统计与生物学意义支撑 | Script+LLM | A/B |
| VENUE.BIO.15 | 数据/代码/材料可用性与补充材料（Supplementary / Extended Data / Supporting Information）命名、引用一致 | Script+LLM | C/F |
| VENUE.BIO.16 | 生物医学会议（MICCAI/ISMB/RECOMB）按对应 proceedings 模板、页数、双盲/匿名与格式 | LLM/Visual | B/C |
