# 输入格式处理指南（LaTeX / Markdown / Word / PDF）

目标：无论用户给什么格式，都尽量同时拿到**源文本**、**编译/渲染结果**和**原始图片**，并如实记录拿不到的检查项。

## 通用探测

```bash
# 查看目录与文件类型
find <paper_dir> -maxdepth 2 -type f | sort
file <paper_dir>/*
```

- 记录所有 `.tex` `.bib` `.md` `.docx` `.pdf` `.png` `.jpg` `.svg` 与图片目录。
- 多格式并存时优先：LaTeX 源 + PDF > Word + PDF > Markdown > 纯 PDF。源文件用于文本/引用/图表环境检查，PDF 用于视觉/版面检查，两者都要看。

## LaTeX

### 定位与读取

1. 找到含 `\begin{document}` 的主 `.tex`（不一定叫 `main.tex`）：
   ```bash
   grep -rl '\\begin{document}' <paper_dir> --include='*.tex'
   ```
2. 读取主文件全部内容以及 `\input{}` / `\include{}` 引用的子文件；读取全部 `\bibliography{}` / `\addbibresource{}` 指向的 `.bib`（以及目录下其他 `.bib`）。
3. 解析所有 `\includegraphics[opts]{path}`，定位原始图文件（注意 `\graphicspath` 与扩展名省略）。

### 编译 PDF（仅当缺少 PDF 时）

优先 `latexmk`；否则按原指南顺序：

```bash
latexmk -pdf -interaction=nonstopmode -shell-escape <main>.tex
# 或
pdflatex -interaction=nonstopmode -shell-escape <main>.tex
bibtex <main>
pdflatex -interaction=nonstopmode -shell-escape <main>.tex
pdflatex -interaction=nonstopmode -shell-escape <main>.tex
# biblatex 项目用 biber 替代 bibtex
```

- 在论文目录编译可能产生中间文件：允许编译（不修改源 `.tex`/`.bib`），在 `phase1_inputs.md` 记录编译命令、是否成功、新产生文件。
- 编译失败：记录错误摘要；仍可用源文件 + 可用材料继续检查，所有需要渲染的视觉项标 `NOT CHECKED (compile failed)`，不得猜结论。
- 若用户明确禁止在论文目录写入任何文件，则复制到临时目录编译或跳过编译并说明。

### 视觉检查

- 用 Read 工具逐页读取编译 PDF；需要放大/逐页图时可用 `pdftoppm -r 150 -png <paper>.pdf <outdir>/page`，再查看 PNG。
- 图中字号必须在编译 PDF 100% 缩放下判断；同时打开原始图文件检查字体族与细节。

## Markdown

- 读全文；解析标题层级、段落、列表、表格、图片 `![](...)`、引用 `[@key]` 或脚注、代码块。
- 运行静态脚本可检查文本类规则（词表、缩写、破折号、精度、重复词、段落长度等）。
- 版面相关规则（widow、跨页、caption 字号、图内字体）需要渲染后检查（如用户提供渲染 PDF 或工具可用）；否则标 `NOT CHECKED (no rendered layout)`。
- 自动编号的 section/图表引用：检查所有图表在正文被提及、图片路径存在。

## Word（.docx）

按可用工具降级：

1. `officecli`（若宿主可用）：检查文档结构、样式、批注、字体、图片与表格。
2. `python-docx`（若已安装）：读取段落、样式名（Heading/Title/Caption）、表格、图片、脚注。
3. **标准库降级**（无第三方依赖）：
   ```python
   import zipfile, re, xml.etree.ElementTree as ET
   # 读 word/document.xml、word/styles.xml、word/comments.xml
   # 提取所有 <w:p> 文本、样式 w:pStyle、表格 w:tbl、图片引用 a:blip r:embed -> word/media/*
   ```
   把 docx 当 zip 解压到 `paper_review_output/extracted_docx/` 仅用于分析，不改原件。
4. 转 PDF 做视觉检查：`soffice --headless --convert-to pdf --outdir <out> <file>` 或 `libreoffice`；若无则标视觉项 `NOT CHECKED (no renderer)`。
5. Word 常见专项检查：
   - 标题是否使用样式（而非手动加粗）→ 结构/可访问性（INFO）；
   - 图表是否嵌入且清晰、图注是否在下方（或按期刊要求）、是否“Figure 1.”格式统一；
   - 字体与字号是否符合目标期刊（正文/图注/表格）；
   - 参考文献是 EndNote/Zotero 域还是纯文本：若纯文本则按文本核查，逐条验证；域代码可解压查看 `word/document.xml`；
   - Word 没有 LaTeX 的 `\citet`/`\citep` 与 `.bib` 字段检查 → 在报告限制中说明，改查文内引用与参考文献表是否一一对应、年份/作者格式是否统一。
   - 静态脚本可对提取出的纯文本跑文本类检查（`--text-file` 可选，或另存 `.md` 后传入）。

## PDF

- 首选 Read 工具按页读取（可指定页码范围，每次≤20 页；长文分段读）。
- 文本提取辅助：`pdftotext -layout` 或 Python `pypdf`/`pymupdf`（若可用）；列出页数、章节、图表页。
- 视觉检查：`pdftoppm -r 150 -png` 渲染页面或 Read 工具直接查看；检查字体、字号、矢量清晰度、空白、widow、图表位置。
- 纯 PDF 的固有限制（必须写入报告）：
  - 无法检查 `.bib` 字段/entry type/重复 key、`\citet`/`\citep`、源码注释/批注开关、LaTeX 命令一致性（P.3）；
  - 无法确认图是否由矢量 PDF 导出（仅能从放大清晰度判断）；
  - 参考文献可逐条按文本 + WebSearch 核验，但字段格式需按可见列表判断。
- 若 PDF 是扫描件（文本不可选）：说明无法做文本级检查，只能做视觉/版式检查，并建议用户提供源文件。

## 输出记录（`phase1_inputs.md` 模板）

```markdown
# Phase 1 Inputs
- Input format: LaTeX | Markdown | Word | PDF | mixed
- Paper root: <path>
- Main source: <path>
- Compiled PDF: <path> (existing / compiled by <cmd> / failed: <reason>)
- Pages: N
- Bib files: <paths> (M entries)
- Figures: list of {type, env, raw file, exists?}
- Tables: count
- Appendix detected: yes/no (sections: ...)
- Venue template hints: ...
- Available checkable items / NOT CHECKED items + reasons:
  - ...
```
