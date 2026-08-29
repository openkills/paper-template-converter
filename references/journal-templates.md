# 期刊模板速查表（起始点，以官网当前页面为准）

链接可能随时间变动。用 WebFetch 打开各页确认最新下载链接，模板下载通常是 .zip（内含 .cls/.sty/示例 .tex）或 Word .dotx。

## 常见期刊 / 出版社模板

| 期刊/出版社 | 模板 (documentclass) | 官方模板入口（起始点） | 关键结构命令 |
|---|---|---|---|
| IEEE 期刊/会议 | IEEEtran.cls | https://www.ieee.org/conferences/publishing/templates.html （模板选择器） | `\title{}`、`\author{}` + `\IEEEauthorblockN{}` / `\IEEEauthorblockA{}`、`\maketitle`、`\begin{abstract}`、`\IEEEpeerreviewmaketitle`（匿名评审）、`\bibliographystyle{IEEEtran}` |
| Elsevier 期刊 | elsarticle.cls | https://www.elsevier.com/researcher/author/tools-and-resources/latex-instructions | `\title{}`、`\author[aff]{name}` + `\address[aff]{}`、`\begin{abstract}`、`\begin{keyword}`、`\bibliographystyle{elsarticle-num}`（数值）或 `elsarticle-harv`（作者-年份） |
| Elsevier CAS | cas-sc.cls / cas-dc.cls | 同上页面（CAS 模板） | `\title{}`、`\author[1]{name}`、`\affiliation[1]{...}`、`\begin{abstract}`、`\begin{keywords}` |
| MDPI 期刊 | MDPI 模板（mdpi 系列 .cls 或 .sty） | https://www.mdpi.com/authors/latex | `\title{}`、`\author{}` + `\address{}`、`\abstract{}`、`\keyword{}`、`\begin{thebibliography}` 固定格式 |
| ACM 会议/期刊 | acmart.cls | https://www.acm.org/publications/proceedings-template | `\title{}`、`\author{}` + `\affiliation{}` + `\email{}`、`\begin{abstract}`、`\begin{CCSXML}`（可选）、`\bibliographystyle{ACM-Reference-Format}` |
| Springer LNCS（会议） | llncs.cls | https://www.springer.com/gp/computer-science/lncs/conference-proceedings-guidelines | `\title{}`、`\author{}` + `\institute{}`、`\maketitle`、`\begin{abstract}`、`\keywords{}`、`\bibliographystyle{splncs04}` |
| Springer Nature 期刊 | sn-jnl.cls | https://www.springernature.com/gp/authors/campaigns/latex-author-support | `\title{}`、`\author{}` + `\affil{}`、`\abstract{}`、`\keywords{}`、`\bibliographystyle{sn-mathphys-num}`（按学科选） |
| IOP 期刊 | iopart.cls / iopconf | https://publishingsupport.iopscience.iop.org/author-guidelines-for-latex/ | `\title{}`、`\author{}` + `\address{}`、`\begin{abstract}`、`\bibliographystyle{iopart-num}` |
| AIP 期刊 | revtex4-2.cls（AIP 版）/ aip 专用 | https://publishing.aip.org/resources/researchers/author-guidelines/ | `\title{}`、`\author{}` + `\affiliation{}`、`\begin{abstract}`、`\bibliographystyle{aipnum4-1}` |
| APS 期刊 | revtex4-2.cls（APS 版） | https://journals.aps.org/authors/latex | `\title{}`、`\author{}` + `\affiliation{}`、`\begin{abstract}`、`\bibliographystyle{apsrev4-2}` |
| 中文期刊（如《自动化学报》） | 期刊官网提供的 .cls | 各期刊官网"投稿指南/模板下载"页面 | 以官网示例 .tex 为准 |

## 结构映射要点（LaTeX → LaTeX）

1. **文档类**：`\documentclass[选项]{新模板.cls}`，选项（期刊/会议、twocolumn、review 等）按示例 .tex 原样复制。
2. **作者与机构**：最常变的部分——IEEE 用 `\IEEEauthorblockN{姓名}` + `\IEEEauthorblockA{机构}`；Elsevier 用 `\author[1,2]{姓名}` + `\address[1]{机构}`；Springer 用 `\author{姓名}` + `\institute{机构}`；MDPI 用 `\author{姓名}` + `\address{机构}`。通讯作者标注符号（`\thanks`/`*`/`\corref`）按各模板约定。
3. **摘要与关键词**：环境名不同（`abstract` 环境 / `\abstract{}` 命令 / `abstract`+`keyword` 环境），按模板示例改写。
4. **参考文献**：优先保留源 `.bib` 内容，只改 `\bibliographystyle{}` 为目标模板的 `.bst`；源是内嵌 `thebibliography` 时转成 `.bib`（或按目标模板要求保持内嵌，视模板而定）。
5. **宏包**：目标模板 preamble 中已有宏包不要重复加载；源文件用到的（`amsmath`、`graphicx`、`booktabs`、`siunitx` 等）若模板未含则补充加载，避免编译报错。

## 图片与特殊内容提醒

- 目标模板多为双栏（IEEE/ACM/Elsevier 双栏），宽图需按模板要求调整宽度（如 `\includegraphics[width=\columnwidth]`）。
- 部分期刊要求图片为 PDF/EPS 矢量格式：源图片为 PNG/JPG 时在报告中提醒分辨率与格式要求。
- 公式编号、交叉引用（`\label`/`\ref`）在新模板下自动重排，不要硬编码编号。
