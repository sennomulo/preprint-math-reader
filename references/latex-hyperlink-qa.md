# LaTeX 版式、超链接与 PDF 验收

## 1. 纸张与版式

```latex
\usepackage[
  paperwidth=160.4mm, paperheight=226.8mm,
  top=16mm, bottom=17mm, left=15mm, right=15mm,
  headsep=4mm, footskip=7mm
]{geometry}
```

- 使用 XeLaTeX + `xeCJK`；中文字体必须嵌入。
- 彩色但克制：米色底 `cream`，靛蓝 `indigo`、青绿 `teal`、琥珀 `amber`、珊瑚 `coral`、淡紫 `lilac`。
- 盒子统一用 `tcolorbox`：`thmbox`、`defbox`、`exbox`、`warnbox`、`reviewbox`、`guessbox`、`answerbox`、`questionbox`。
- TikZ 图必须真实绘制；长图用 `\resizebox{\linewidth}{!}{...}` 防溢出。
- 表格长文本用 `tabularx`，避免过宽。

## 2. hyperref 选项

```latex
\usepackage{hyperref}

\hypersetup{
  colorlinks=true,
  linkcolor=teal,
  urlcolor=indigo,
  citecolor=teal,
  linktoc=all,
  bookmarksnumbered=true,
  bookmarksopen=true,
  bookmarksopenlevel=1,
  pdfborder={0 0 0},
  pdftitle={...},
  pdfsubject={...},
  pdfkeywords={...}
}
```

- `linktoc=all`：目录文字与页码都可点击。
- `bookmarksnumbered=true`：PDF 书签带章节编号。
- `colorlinks=true`：不画丑陋的边框，用颜色区分链接。

## 3. 标签与锚点

### 3.1 命名

```text
chap:1 ... chap:7, chap:appendix, chap:front
sec:1-1 ... sec:6-10, sec:5-fixedline
thm:1.1, def:1.1, cor:3.2
ex:1.1, sol:1.1
```

### 3.2 定理/定义/推论锚点

**关键坑**：`\phantomsection\label{thm:1.2}` 不会自动把 `\ref{thm:1.2}` 的显示编号设成“1.2”。`\label` 读取的是 `\@currentlabel`，此时它仍是上一个节号（如 1.4），于是 `\ref{thm:1.2}` 会显示“1.4”，虽然链接能跳对位置。

正确宏：

```latex
\makeatletter
\newcommand{\anchor}[2]{%
  \phantomsection
  \def\@currentlabel{#2}%
  \label{#1}%
}
\makeatother
```

使用：

```latex
\anchor{thm:1.2}{1.2}
\begin{thmbox}{定理 1.2（和与积保持代数独立）}
...
\end{thmbox}
```

`\solitem` 也要设置 `\@currentlabel`：

```latex
\makeatletter
\newcommand{\solitem}[1]{%
  \par\medskip\noindent
  \phantomsection
  \def\@currentlabel{#1}%
  \label{sol:#1}%
  \textbf{\textcolor{indigo}{#1}}\quad
}
\makeatother
```

### 3.3 跳转宏

```latex
\newcommand{\chapref}[1]{\hyperref[chap:#1]{第 #1 章}}
\newcommand{\thmref}[1]{\hyperref[thm:#1]{定理 #1}}
\newcommand{\defref}[1]{\hyperref[def:#1]{定义 #1}}
\newcommand{\corref}[1]{\hyperref[cor:#1]{推论 #1}}
\newcommand{\exref}[1]{\hyperref[ex:#1]{习题 #1}}
\newcommand{\solref}[1]{\hyperref[sol:#1]{解答 #1}}
```

显示文字和标签键可以分开；例如 `\thmref{1.2}` 的键是 `thm:1.2`，显示是“定理 1.2”。若题号与定理号不一致（如论文 Corollary 1.2 在书中是定理 6.1），**显示文字必须用书内编号**，键用书内标签。

## 4. 章节、节与图表引用

- 章：`\chapter{...}\label{chap:1}`。
- 节：`\section{...}\label{sec:1-1}`。
- 无编号小节：`\phantomsection\section*{...}\label{sec:5-fixedline}`。
- 图表：`\label{fig:3.1}`，引用用 `图~\ref{fig:3.1}`。
- 公式：`\label{eq:...}`，引用用 `\eqref{eq:...}`。

## 5. 批量替换的坑

### 5.1 `\markboth` 不能塞超链接

页眉标记：

```latex
\markboth{第 1 章\quad 从“无理”到“代数独立”}{...}
```

批量把“第 1 章”替换成 `\chapref{1}` 会把超链接塞进页眉，可能产生损坏的 PDF 字符串或排版问题。替换时先保护所有 `\markboth{...}{...}` 行。

### 5.2 “上一本第 4 章”不是本书第 4 章

批量替换“第 X 章”之前，先保护：

```text
上一本第 4 章
上一本第 6 章
```

否则会把对前作的引用错误链接到本书章节。

### 5.3 不要制造嵌套超链接

已经构造好的链接：

```latex
\hyperref[sec:6-5]{第 6 章第 4 步}
```

若再被“第 6 章 → `\chapref{6}`”的批量替换扫一遍，会变成 `\hyperref[sec:6-5]{\chapref{6}第 4 步}`，形成嵌套链接。做法：

- 先把已有的 `\hyperref[...]{...}` 保护成占位符；
- 再做普通文本替换；
- 最后恢复占位符。

### 5.4 表格单元格与大括号

表格中的 `{定理 1.1}` 前面有 `{`，若正则用 `(?<!\{)定理` 会跳过它。附录表格单独处理：

```latex
{\thmref{1.1}} & 完整陈述；应用给出 \\
```

或者不用前面的 `{`，直接写 `\thmref{1.1}`。

### 5.5 PDF 书签里的数学

带数学的章节标题：

```latex
\section{单位三角形：\texorpdfstring{$3n/2$}{3n/2} 从哪里来}
```

PDF 字符串中不要出现 `^`、`$`、`\pi` 等，hyperref 会警告“Token not allowed in a PDF string”。可以用纯文字：

```latex
\texorpdfstring{$e^\pi$}{e 的 pi 次方}
\texorpdfstring{$2^q$}{2 的 q 次方}
```

### 5.6 附录表格里的“第 6 章第 4 步”

如果要整段可点击，用：

```latex
\hyperref[sec:6-5]{第 6 章第 4 步}
```

不要先 `\chapref{6}` 再手打“第 4 步”，否则只有“第 6 章”可点。

## 6. 习题与解答分页

```latex
\clearpage  % 解答另起一页
```

- 建议习题前也 `\clearpage`，让习题从新页开始；若某章只多出两行，优先删题/压缩提示，而不是取消解答分页。
- 解答标题必须和习题标题视觉上可区分，并写一句“以下解答与题目分开排版”。

## 7. 编译

```powershell
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

第一遍生成 `.aux/.toc/.out`，第二遍交叉引用才稳定。

## 8. 日志检查

```powershell
Select-String -Path main.log -Pattern 'Overfull|Undefined|undefined|Multiply defined|Missing character|Token not allowed|Hyper reference'
```

目标：无输出（或只剩宏包信息行）。

常见警告：

- `Hyper reference ... undefined`：第一遍正常；第二遍还在就是标签未定义或拼错。
- `Token not allowed in a PDF string`：章节标题里有数学，改 `\texorpdfstring`。
- `Overfull \hbox`：长公式、长表格、长 URL；用 `\resizebox`、`\url` 或换行。
- `Underfull \hbox`：通常是表格列宽分配，不影响正确性，但可微调。

## 9. 自动验收脚本

```powershell
python scripts/verify_pdf.py `
  --pdf C:\schanuel-book\main.pdf `
  --tex-dir C:\schanuel-book `
  --width-mm 160.4 --height-mm 226.8 `
  --banned "显然,易得,同理"
```

脚本会检查：

- 页数、纸张尺寸（mm）；
- PDF 书签（TOC）条目数；
- 总链接数、内部跳转数、外部 URI 数；
- `.tex` 中 `\ref`/`\hyperref` 的目标是否都在 `.aux` 的标签里；
- 禁用词是否出现；
- 可选：`main.log` 中的坏模式。

## 10. 人工抽查链接

至少抽查 10 个：

1. 目录中的章、节、习题、解答各 1 个；
2. 正文中的章引用 1 个；
3. 正文中的定理引用 1 个；
4. 习题引用 1 个；
5. 解答引用 1 个；
6. 外部网址 1 个（GitHub / Lean 文档）。

用 PyMuPDF 读取页面链接：

```python
import pymupdf
doc = pymupdf.open("main.pdf")
for link in doc[page_index].get_links():
    print(link.get("kind"), link.get("page"), link.get("uri"), link.get("nameddest"))
```

内部跳转在 PyMuPDF 中通常是 `kind == LINK_NAMED`，`page` 是目标页（0-based），`nameddest` 是 hyperref 生成的锚点名。检查 `page` 是否与正文实际页码一致，并肉眼确认跳转后的页面确实显示目标定理/章节开头。

## 11. 最终验收清单

- [ ] 两遍 xelatex 通过。
- [ ] 纸张尺寸精确（160.4 × 226.8 mm）。
- [ ] 页数与预期一致，无空白页/半空页（习题分页导致的少量留白可接受）。
- [ ] 字体嵌入。
- [ ] 目录/书签条目完整。
- [ ] 内部链接目标正确，无嵌套链接。
- [ ] `\ref` 编号与链接文字一致。
- [ ] 外部网址可点击。
- [ ] 无 Overfull、无 undefined reference、无重复标签。
- [ ] 禁用词为零。
- [ ] 所有“文字示意”标注到位。
