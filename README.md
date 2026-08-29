# Paper Template Converter · 论文模板转换技能

一个 AI 助手技能（Skill）：**把用户已有的一篇文章（Word .docx 或 LaTeX .tex）转换成目标期刊要求的投稿模板格式**，输出可直接编译/使用的完整文件。

适用于：论文换投其他期刊需要改模板、会议转期刊、从 Word 初稿一键生成期刊 LaTeX 模板、把 LaTeX 文章转成 Word 投稿版等场景。

## 功能特点

- 🔄 **支持四种转换路径**：LaTeX → LaTeX（最常见）、Word → LaTeX、LaTeX → Word、Word → Word
- 📥 **自动获取期刊模板**：用户给期刊名即可（也可以直接提供模板文件），支持 IEEE、Elsevier、ACM、Springer、MDPI、IOP、AIP、APS 等主流出版社
- 🔍 **无损解析源文章**：LaTeX 追踪所有 `\input`/`\include` 子文件 + `.bib`；Word 提取标题、样式层级、表格、图片、公式
- ✏️ **智能结构映射**：作者格式（`\IEEEauthorblockN`/`\author[aff]`/`\author+\institute` 等）、章节命令、参考文献 `.bst` 自动适配目标模板
- ✅ **编译验证**：利用本机 TeX Live 对 LaTeX 输出做 `latexmk -pdf` 完整编译，直至零错误
- 📊 **交付完整**：输出完整的 `.tex`（含目标模板 preamble）或 `.docx`，以及 `.bib`、图片、模板 `.cls` 等辅助文件，附带转换报告

## 工作原理

```
用户提供源文章(.tex/.docx) + 目标期刊
        │
        ▼
┌──────────────────────────────────────────────────┐
│ 阶段1  获取目标期刊模板（用户提供 / 自动下载）    │
│ 阶段2  解析源文档内容（提取元数据、正文结构）     │
│ 阶段3  执行格式转换（映射到新模板的命令风格）     │
│ 阶段4  latexmk -pdf 编译验证 + 输出交付报告      │
└──────────────────────────────────────────────────┘
        │
        ▼
  完整模板文件(.tex/.docx) + 转换报告
```

## 目录结构

```
paper-template-converter/
├── SKILL.md                       # 技能主文件（含五阶段工作流指令）
├── references/
│   └── journal-templates.md       # 期刊模板速查表与结构映射指南
├── scripts/
│   └── download_template.py       # 模板下载与解压工具
├── README.md                      # 本说明文件
└── LICENSE                        # MIT 许可证
```

## 安装说明

技能是一个包含 `SKILL.md` 的文件夹。不同 AI 客户端发现技能的目录不同，把 `paper-template-converter` 整个文件夹放进任一支持的目录即可。

### ZCode

```
~/.agents/skills/paper-template-converter/
```

或在工作区级：`<项目根>/.zcode/skills/paper-template-converter/`

### OpenCode

```
# 全局（所有项目可用）
~/.config/opencode/skill/paper-template-converter/

# 仅某项目
<项目根>/.opencode/skill/paper-template-converter/
```

### 其他客户端（Claude Code / Codex / Cursor 等）

按各工具文档将文件夹放入对应的技能发现目录即可。`~/.agents/skills/` 是跨工具标准目录，支持该标准的工具会自动发现。

## 使用方法

### 基础用法

直接向 AI 描述需求，技能会自动触发：

> 把这篇论文改成 IEEE Transactions 的格式：`D:\papers\my_paper.tex`
> 我的文章是 `article.docx`，想投 MDPI Sensors，帮我转成 LaTeX 模板格式
> 换投 Elsevier 期刊，把这篇文章的模板从 IEEEtran 改成 elsarticle

也可以先用斜杠命令强制加载：`/paper-template-converter 把……`

### 场景示例

| 输入格式 → 输出格式 | 示例提示 |
|---|---|
| LaTeX → LaTeX | "把 `paper.tex`（含 `refs.bib`）转成 ACM 会议模板" |
| Word → LaTeX | "把 `paper.docx` 转成 Springer LNCS 格式的 LaTeX 文件" |
| LaTeX → Word | "把 `paper.tex` 转换成 Word，用这个 `.dotx` 模板" |
| 用户提供模板 | "这是我下载的 IEEE 模板压缩包，把我的文章改过去" |

### 输出示例

输出的 LaTeX 文件：

```latex
\documentclass[conference]{IEEEtran}
\usepackage{amsmath, amssymb}
\usepackage{graphicx}

\title{A Study on Attention-Based Models for Long Sequence Processing}

\author{\IEEEauthorblockN{Alice Wang\IEEEauthorrefmark{1} and Bob Li\IEEEauthorrefmark{2}}
\IEEEauthorblockA{\IEEEauthorrefmark{1}Department of Computer Science, Tsinghua University\\
\IEEEauthorrefmark{2}School of Electronics, Peking University}}
% ...正文、公式、表格、图表、参考文献全部保留...
```

转换报告内容：
- 做了什么（结构映射概况）
- 编译结果（通过 / 警告项）
- 需要人工复核的清单（图片格式、公式完整性、页数限制等）

## 支持的期刊模板

内置速查表（`references/journal-templates.md`）覆盖以下常见出版社/期刊的模板下载入口与关键结构命令：

| 出版社 | 模板类 | 说明 |
|---|---|
| IEEE Transactions/Conference | `IEEEtran.cls` | 期刊 / 双栏 / 会议 |
| Elsevier 系列 | `elsarticle.cls` / `cas-sc.cls` | 数值/作者-年份引用 |
| Springer LNCS | `llncs.cls` | 会议论文集 |
| Springer Nature | `sn-jnl.cls` | 期刊 |
| ACM | `acmart.cls` | 会议/期刊 |
| MDPI | MDPI 模板 | 各类期刊通用 |
| IOP | `iopart.cls` | |
| AIP/APS | `revtex4-2.cls` | 物理类 |

**链接可能随时间变动**，更新时用 WebFetch 打开各出版社官网确认最新入口即可。

## 命令行工具

脚本 `scripts/download_template.py` 可独立使用，用于下载并解压期刊模板：

```bash
python download_template.py <模板下载URL(zip/cls/dotx直链)> <目标目录>
```

示例：
```bash
# 下载并解压 IEEE 模板
python download_template.py https://www.ieee.org/templates/ieee-zip.tip template_dir/
```

依赖：Python 标准库（urllib、zipfile）。

## 常见问题

**问：为什么要编译验证？**<br>答：LaTeX 模板差异大——宏包冲突、命令不可用、字体缺失等只靠人眼看不出来。编译到零错误才保证用户拿到手就能用。

**问：源文章用了我电脑上没有的宏包？**<br>答：TeX Live 2022 覆盖了绝大多数常见宏包；少数缺失的会在编译报错时自动提示，技能会尝试安装或给出替代方案。

**问：Word 里的公式能转成 LaTeX 吗？**<br>答：Word OMML 公式自动转 LaTeX 依赖 Pandoc 等工具。如果本机没有 Pandoc，脚本会在公式位置留标记 `% TODO：公式待人工补全`，在转换报告中一并列出。

**问：会改变我的文章内容吗？**<br>答：不会。只改版式与结构命令，不改变文字、数据、公式；参考文献编号会因 `.bst` 不同而重排，这不影响内容。

## 许可证

[MIT](LICENSE) © kksmd520