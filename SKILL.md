---
name: paper-template-converter
description: >-
  将用户提供的论文（Word .docx 或 LaTeX .tex）转换为目标期刊要求的模板格式，
  输出完整的 LaTeX 文件或 Word 文档。适用于论文换投其他期刊、会议换模板、
  把 Word 初稿转成期刊 LaTeX 模板、把 LaTeX 转成 Word 投稿版等场景。
  当用户提到「换期刊换模板」「转成XX期刊的格式」「投XX期刊需要什么模板」
  「convert my paper to the template of XX journal」等需求时触发，
  即使没有明确说"模板"二字，只要涉及把已有文章改成另一期刊要求的格式也触发。
---

# Paper Template Converter · 论文模板转换

把用户已有的一篇文章（Word 或 LaTeX）转换成目标期刊的投稿模板，输出可直接编译/使用的完整文件。
目标模板由用户提供，或按期刊名从官方渠道下载。转换后必须验证产出文件可用（LaTeX 编译通过 / Word 可正常打开）。

## 工作流程

### 阶段 0：收集输入
确认三件事（缺什么问什么，一次问清）：
1. **源文章**：`.tex` 文件路径（含其引用的所有文件）或 `.docx` 文件路径。
2. **目标期刊模板**：用户直接提供模板文件（`.zip` / `.cls` / `.sty` / Word `.dotx`），或只给期刊名称（由智能体下载）。
3. **输出格式**：`.tex`（LaTeX）或 `.docx`（Word）。没说时按目标期刊惯例判断——多数科技期刊首选 LaTeX；仅提供 Word 模板的期刊输出 Word。
另外确认特殊情况：参考文献来源（`.bib` 文件路径或内嵌 bibliography）、图片文件所在目录、是否需要保留图表编号。

### 阶段 1：获取目标期刊模板
- **用户提供了模板**：解压/读取，确认包含 documentclass 与必要文件。
- **只有期刊名**：
  1. 先查 `references/journal-templates.md` 中的已知模板源（覆盖 IEEE / Elsevier / Springer / ACM / MDPI / LNCS / IOP / AIP 等）。
  2. 用 WebFetch 打开该期刊官网的 "Instructions for Authors / Template / Submission Guidelines" 页面，找到模板下载链接（通常是 `.zip`，内含 `.cls`/`.sty`/示例 `.tex`）。链接失效时在官网内搜索新的入口。
  3. 用脚本下载并解压：
     ```
     python "<skill_dir>/scripts/download_template.py" <模板zip或cls直链> <目标目录>
     ```
  4. 检查解压结果：找到 `.cls`（或 Word `.dotx`），阅读示例 `.tex` 弄清模板要求的结构与命令。
- **找不到官方模板**：如实告知用户，提供最近似的替代方案（如该出版集团的其他期刊模板），由用户决定是否继续。

### 阶段 2：解析源文章内容
目标是把内容无损地提取成"语义结构"，再映射到新模板，而不是改字。
- **LaTeX 源**：
  - 读取主 `.tex`，追踪所有 `\input{...}` / `\include{...}` 的子文件并合并。
  - 提取元数据：`\title`、`\author`（含脚注/机构标注）、`\date`、摘要环境、关键词。
  - 提取正文结构：章节（`\section`/`\subsection` 等）、定理/公式环境、表格（`tabular` + `caption`）、图片（`includegraphics`）、引用（`.bib` 或 `thebibliography`）。
  - 记录宏包依赖（`amsmath`、`graphicx`、`natbib` 等），转换后需要在新模板里保留必要宏包。
- **Word 源**：
  - 用 python-docx（或 docx 技能）读取：文档标题、作者行、各级标题（按样式层级）、正文段落、表格、图片、公式。
  - 公式（OMML）无法直接读取为 LaTeX 时，用 pandoc 或 latex 类库提取；两者都不可用时标记公式位置，提醒用户转换后人工补公式。
- 输出一份**内容清单**（标题/作者/章节数/图表数/公式数/参考文献数），与用户确认后进入转换。

### 阶段 3：执行转换
按输入/输出格式组合走对应路径：

**LaTeX → LaTeX（最常见）**
1. 用目标模板的 `\documentclass` 与 preamble 替换源文件的 preamble，保留模板示例中的全部必需命令（如 IEEEtran 的 `\IEEEauthorblockN`、Elsevier 的 `\author[aff]{}` + `\address{}`、MDPI 的 `\title{}`+`\author{}`+`\address{}` 组合）。
2. 映射元数据：标题、作者（含机构、通讯作者标注）改写成目标模板的作者命令格式。
3. 正文内容原样保留，仅调整与模板相关的命令差异（如定理环境名称、`\ref`/`\label` 规则一般不变）。
4. 表格/图片/公式环境按模板要求调整（IEEE 用 `\IEEEeqnarray` 可选；一般 `equation`/`align` 即可）。
5. 参考文献：目标模板的 `.bst`（如 `IEEEtran.bst`、`elsarticle-num.bst`、`sn-mathphys-num.bst`）+ `.bib`，或模板要求的内嵌 `thebibliography` 格式。若源是 `thebibliography` 而模板用 `.bib`，将条目转成 `.bib`；反之亦然。
6. 编译验证（见阶段 4）。

**Word → LaTeX**
1. 按阶段 2 提取的结构生成目标模板 LaTeX 文件，逐段映射：标题→`\title`，样式"标题 1"→`\section`，"标题 2"→`\subsection`，正文段落→普通段落，表格→`tabular`+`caption`，图片→`includegraphics`（先把 Word 里嵌入的图片导出为文件）。
2. 公式转换为 LaTeX 公式代码；无法自动转换的，在代码中留 `% TODO: 公式待人工补全` 标记并列入报告。
3. 编译验证。

**LaTeX → Word / Word → Word**
1. 生成目标 Word 模板的 `.docx`：以目标模板 `.dotx`（或示例 `.docx`）为基础复制并填充内容，保留其页眉、页脚、字体与段落样式。
2. 若目标期刊只给 Word 模板：用 python-docx 按模板样式逐段套用（标题样式、正文样式、图表题注样式）。
3. 告知用户 Word 格式差异（如字体嵌入、公式对象）建议在 Word 中复核。

**通用原则**
- 只改版式与结构命令，不改内容文字；保留所有图表、公式、引用。
- 不编造文献条目；引用编号在新模板下会自动重排，不要手动硬编码编号。
- 图片文件需与新 `.tex` 在同一目录（或通过 `\graphicspath` 指定），必要时转换格式（EPS→PDF 用 `epstopdf`）。

### 阶段 4：编译验证与交付
- **LaTeX 输出**：用 `latexmk -pdf`（或 `pdflatex` 两遍 + `bibtex`）编译，确认无错误（error），修复所有报错直到编译通过；警告（warning）尽量清理并列入报告。没有 LaTeX 环境时做静态检查（配平环境、必填命令齐全）并如实说明未编译。
- **Word 输出**：确认文件可被 python-docx 正常打开、样式与内容完整。
- **交付**：
  1. 完整的 `.tex`（含模板 preamble，可直接编译）或 `.docx` 文件，以及需要的辅助文件（`.bib`、图片目录、模板 `.cls`）。
  2. **转换报告**：做了什么（文档结构、作者格式、参考文献风格）、编译结果（通过/警告项）、需要人工复核的内容清单（Word 公式、图片分辨率、缺失包、特殊符号）。
  3. 提醒用户核对：目标期刊官网的投稿要求可能与模板默认值有出入（如页数限制、匿名评审要求）。

## 注意事项
- 模板文件、`.cls`、`.bib` 等都属于交付物，转换后把它们和 `.tex` 放在同一输出目录，保证用户拿到就能编译。
- 期刊模板链接经常变动：以官网当前页面为准，`references/journal-templates.md` 只作起点。
- 中文文章转英文期刊：内容文字照原样保留（不翻译），只做格式转换；需要翻译时单独询问用户。
- 若目标期刊要求匿名投稿，提醒用户并（按用户指示）去除作者信息与致谢。
- 转换涉及的是格式与结构，不是内容改写；不要润色、删改或添加原文没有的内容。
