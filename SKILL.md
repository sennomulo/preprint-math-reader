---
name: preprint-math-reader
description: "把前沿数学预印本调查、核验并撰写成可自学的教材型中文读本：先固定论文版本与证据状态，再按“先例证后定义、先猜后证、每章三问、Parker 式犯错教学、文字示意、严格习题与解答分页”的章节契约写作，最后用 LaTeX/TikZ 编成单一 PDF，并完成定理跳转、章节跳转、习题跳转与版式验收。适用于从预印本写数学读物、改写旧讲稿、制作带超链接的 LaTeX 教材 PDF。"
license: MIT
metadata:
  author: sennomulo
  tags: [mathematics, textbook, preprint, latex, tikz, hyperref, evidence, exercise-design]
---

# Preprint Math Reader

把前沿数学预印本变成一本读者能自学的教材型读物。核心不是“把论文翻译成中文”，而是同时完成四件事：

1. **证据分级**：把论文声明、Lean 形式化范围、Comparator 陈述与同行评审分开。
2. **叙事重构**：用一条主线把定义、定理、例子、错误推理和习题串起来。
3. **教学契约**：每个正式定义前有可手算例子，每个重要定理前有猜测引导，每章三问在结尾回收。
4. **工程验收**：单一 PDF、固定纸张尺寸、真实 TikZ 图、可点击的章节/定理/习题/解答/网址跳转，以及零未定义引用、零溢出。

> 本 skill 默认输出中文教材型读物；用户指定其他语言或版式时，以用户要求为准。

## 何时使用

在以下任务中加载本 skill：

- 用户给出几篇数学预印本（或一个论文仓库），要求写成“读物”“讲义”“教材”“科普书”“小册子”。
- 需要把已有书稿改造成更严格的教材：补例子、补三问回收、重写习题、把正文证明移到习题、给解答分页。
- 需要给 LaTeX 教材加章节跳转、定理跳转、定义/推论跳转、习题与解答跳转、网址链接。
- 需要核对“某定理是否已被证明”“Lean 验证到什么范围”“$e\pi$ 与 $e^\pi$ 是否是一回事”这类证据与记号问题。

不适用于：只要求快速摘要一篇论文（用普通文献综述流程即可）；或只要求润色一段文字而没有教材结构与交付要求。

## 核心原则

1. **先调查，后写作。** 未固定论文版本、未核对定理编号之前，不写正文。
2. **先证据，后结论。** 不用“已证明”三个字覆盖“预印本宣称”“Lean 文档列入范围”“Comparator 文件含 `sorry`”“同行评审完成”四种不同状态。
3. **先例子，后定义。** 每个正式定义前先给 $n=2$、$2\times2$ 或可手算的具体例子。
4. **先猜测，后定理。** 重要定理前用一两句话引导读者猜结论，定理出现时对照猜测。
5. **每章三问。** 章首列 3 条“读完本章你能回答的问题”，章末逐条回收。
6. **错误是教学材料。** 全书至少 3 处（建议 5 处）“貌似合理的错误推理”：先顺着走，再拆掉，再修复。
7. **视觉诚实。** 真图用 TikZ 实际绘制；只用文字/表格/坐标描述画面时，必须标注“文字示意”，不得暗示有真实插图。
8. **证明不用“显然/易得/同理”。** 每一步给理由；需要省略时明说“本书简化”或“证明见习题 X”。
9. **习题只依赖本章及此前内容。** 难题给提示或拆成循序渐进的小题；解答另起一页，行文质量与正文相当。
10. **链接必须验收。** `\ref` 显示的编号、链接目标页面、书签文字三者一致；不能只看“能编译”。

## 标准工作流

### Phase 0：确认交付契约

先确认或合理默认：

- 语言与读者：中文；修完大学公共数学（微积分、线性代数、概率论）的理工科读者；不假设抽象代数、代数几何、Lean 深入背景。
- 成品：单一 PDF，默认纸张 `160.4mm × 226.8mm`（iPad / GoodNotes 友好）。
- 结构：7 章左右 + 附录，具体按材料调整。
- 版式：彩色但克制；`tcolorbox` 盒子；TikZ 图；中文正文字体嵌入。
- 必须保留的诚实条款：预印本未经同行评审；Lean Comparator 的覆盖边界；含 `sorry` 的文件只能当陈述。

如果用户没有指定纸张、页数或语言，采用上述默认值，并在交付时说明。

### Phase 1：资料调查与证据账本

读取原始论文或仓库源码，建立 `references/evidence-ledger.md` 式的账本：

| 字段 | 要求 |
|---|---|
| 论文 | 标题、作者/仓库、版本日期、URL、commit（能取到就固定） |
| 定理锚点 | 论文中的 Theorem/Corollary/Proposition 编号与源码 label |
| 精确陈述 | 假设、结论、常数、参数依赖；不要凭印象复述 |
| 本书位置 | 第几章、第几节、是否简化 |
| 证据状态 | 预印本声明 / 论文给出证明 / Lean 文档称已形式化 / Comparator 含 `sorry` / 已同行评审 |
| 记号陷阱 | 易混符号（如 $e\pi$ vs $e^\pi$）、尺度因子、底数、归一化 |

硬规则：

- 论文是预印本时，正文用“预印本 [X] 宣称证明了……”或“按预印本 [X] 的陈述”，不写“数学界已经公认”。
- Comparator 文件含 `sorry` 时，只能称为“精确陈述”或“待检验命题”，不能称为“已完成的 Lean 证明”。
- Lean 文档列出的形式化范围与 Comparator 覆盖范围要分开；Comparator 不覆盖的定理要逐条说明。
- 同一结论被论文使用多次时，数清次数并列出每次的参数（例如 Schanuel 证明五个常数的代数独立时用了三次，不是四次）。

详细案例与检查表见 `references/evidence-ledger.md`。

### Phase 2：设计叙事主线

不要按论文目录逐节翻译。先写一条“从问题到答案”的主线，例如本项目：

1. 从“无理”到“代数独立”；
2. 复习张量、限制、谱点、导线与定价表；
3. 算术张量几何的两种误差；
4. 迹、位与阿代尔比较；
5. 周期、路径与单值群；
6. 证明骨架：从微分独立到 Schanuel；
7. Lean、边界与争议；
8. 附录：符号表、定理索引、一页纸路线图。

为主线每一环回答：

- 它解决什么困难？
- 它依赖前面哪一章？
- 它进入最终结论的哪一步？
- 如果跳过它，读者会误以为哪一步“显然”？

详细章节契约见 `references/book-architecture.md`。

### Phase 3：逐章写作

每章执行同一份“章节契约”（可直接复制 `templates/chapter-contract.md`）：

1. **章首三问**：3 条“读完本章你能回答的问题”。
2. **引子**：用一个可手算例子或一个反例进入，不先上定义。
3. **定义前例子**：每个 `defbox` 前有一个 `exbox`，给出 $n=2$ 或 $2\times2$ 的最小算例。
4. **定理前猜测**：重要 `thmbox` 前用 `guessbox` 让读者先猜，再对照。
5. **证明**：每一步给理由；禁用“显然/易得/同理”；过长的技术证明给“本书简化”的边界。
6. **错误推理**：至少 3 处，模式为“貌似合理的推理 → 顺着走 → 反例/拆解 → 修复”。
7. **文字示意**：纯文字画面必须加“文字示意”；有 TikZ 图时用 `figure` 式图注说明“TikZ 绘制”。
8. **章末三问回收**：`answerbox` 逐条回答章首三问。
9. **习题与解答**：按 `references/exercise-design.md` 设计；解答 `\clearpage` 另起一页。
10. **跨章引用**：用统一标签和跳转宏，不手打“第 5 章”“定理 5.1”而不加链接。

写作语气：自然、克制，可用第一人称；不堆网络流行语；不油腻。术语第一次出现给中英文对照。

### Phase 4：习题与解答

每章 5–6 道，遵守：

- 只依赖本章及此前已经讲过的内容；列一张“题目—依赖章节—是否超纲”的审计表。
- 可以是计算、证明衍生结论、反例、概念模型，也可以把正文某个证明“挖掉”放在习题里。
- 难题给提示，或拆成 `(a)(b)(c)` 分步；提示不能直接把答案说完。
- “习题解答”必须另起一页（`\clearpage`），与“习题”保持距离。
- 解答给完整推理、理由和必要的中间步骤，行文质量与正文相当，不能只给最终答案。
- 正文中被移到习题的证明，要在原位置留一句“证明留作习题 X”并给思路提示。

详细模式与检查表见 `references/exercise-design.md`。

### Phase 5：LaTeX 版式与超链接

#### 版式骨架

- `geometry` 固定纸张：`paperwidth=160.4mm,paperheight=226.8mm`。
- 颜色克制：米色底 + 靛蓝/青绿/琥珀/珊瑚/淡紫；`tcolorbox` 做 `thmbox`、`defbox`、`exbox`、`warnbox`、`reviewbox`、`guessbox`、`answerbox`、`questionbox`。
- `titlesec` 做章节标题；`fancyhdr` 做页眉；前言罗马页码，正文阿拉伯页码。
- 图用 TikZ 矢量图，不伪造“真实插图”。

#### 超链接骨架

统一标签命名：

```text
chap:1 ... chap:7, chap:appendix, chap:front
sec:1-1 ... sec:6-10
thm:1.1, def:1.1, cor:3.2
ex:1.1, sol:1.1
```

统一宏：

```latex
\newcommand{\anchor}[2]{\phantomsection\def\@currentlabel{#2}\label{#1}}
\newcommand{\chapref}[1]{\hyperref[chap:#1]{第 #1 章}}
\newcommand{\thmref}[1]{\hyperref[thm:#1]{定理 #1}}
\newcommand{\defref}[1]{\hyperref[def:#1]{定义 #1}}
\newcommand{\corref}[1]{\hyperref[cor:#1]{推论 #1}}
\newcommand{\exref}[1]{\hyperref[ex:#1]{习题 #1}}
```

`\anchor` 必须设置 `\@currentlabel`，否则 `\phantomsection\label{thm:1.2}` 后 `\ref{thm:1.2}` 会打印“所在节的编号”，而不是“1.2”。`\solitem` 也要设置 `\@currentlabel`。

`hyperref` 选项：

```latex
\hypersetup{
  colorlinks=true, linkcolor=teal, urlcolor=indigo, citecolor=teal,
  linktoc=all, bookmarksnumbered=true, bookmarksopen=true,
  bookmarksopenlevel=1, pdfborder={0 0 0},
  pdftitle={...}, pdfsubject={...}, pdfkeywords={...}
}
```

带数学的章节标题用 `\texorpdfstring{$e^\pi$}{e 的 pi 次方}`，PDF 书签文字不要用 `^`、`$` 或 `\pi`，否则 hyperref 会反复警告。

`\markboth`、TikZ 节点、表格单元格里的章/定理引用也要处理：

- 先保护 `\markboth{...}{...}`，不要把超链接塞进页眉标记。
- “上一本第 4 章”不是本书第 4 章，批量替换“第 X 章”前先保护“上一本第 X 章”。
- TikZ 节点可写成 `{\chapref{2}\\...}`。
- 附录表格的 `{定理 1.1}` 这类单元格可直接放 `\thmref{1.1}`。
- 已经构造好的 `\hyperref[...]{...}` 要防止被二次套娃成嵌套链接。

详细可复制片段与常见问题见 `references/latex-hyperlink-qa.md`。

### Phase 6：编译与验收

编译：

```powershell
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

验收清单：

- [ ] 连续两遍 `xelatex` 通过。
- [ ] `main.log` 无 `Overfull`、`Undefined`、`Multiply defined`、`Missing character`、`Token not allowed`、`Hyper reference ... undefined`。
- [ ] 纸张尺寸精确到目标值（默认 160.4mm × 226.8mm）。
- [ ] 字体嵌入（`pdffonts main.pdf` 中中文字体 `emb=yes`）。
- [ ] 目录/书签条目数与章节、习题、解答一致。
- [ ] 目录、章节、定理、定义、推论、习题、解答、附录表格、网址链接数量正常。
- [ ] 抽查至少 10 个链接：章节、定理、习题、解答、外部网址各至少 1 个；目标页面正确。
- [ ] 习题页与解答页：解答另起一页，无溢出，无孤行。
- [ ] 禁用词扫描：`显然|易得|同理` 为零。
- [ ] “文字示意”标注检查：纯文字画面均有标注；TikZ 图注说明“TikZ 绘制”。
- [ ] 习题依赖扫描：无“使用后续章节定义/定理/记号”的题。
- [ ] 预印本/Lean 诚实条款仍在正文与附录中。

可运行脚本 `scripts/verify_pdf.py` 做页码、尺寸、书签、链接、标签引用与禁用词检查。

### Phase 7：交付

交付时给出：

1. 最终 PDF 路径、页数、纸张尺寸、编译结果。
2. 习题改造摘要（每章题数、难度设计、解答分页）。
3. 超链接验收摘要（标签数、链接数、抽查结果）。
4. 提示词优化四段式输出（若本轮同时要求优化提示词）：
   - 问题诊断
   - 推荐框架
   - 优化版本（可直接复制）
   - 优化说明

## 证据与诚实条款（默认写进书）

- 所据论文是预印本时，写明发布日期、仓库链接、未经同行评审。
- Lean 文档与 Comparator 分开写：文档列出的形式化范围 vs Comparator 覆盖范围。
- 含 `sorry` 的 Comparator 文件只能视为精确陈述。
- 公式化简必须标“本书简化”；不能把简化版说成论文原定理。
- 不编造引用、图片、数值或“专家已核对”。
- 不把“预印本宣称”写成“学界公认”。

## 本项目案例：Schanuel / 算术张量几何读本

本项目最终成品是 86 页中文读本，解释：

1. Arithmetic tensor geometry 是什么；
2. 为什么 $e+\pi$ 是无理数；
3. $e\pi$ 是否也被证明为无理数。

从该项目沉淀出的关键教训：

- **记号陷阱**：$e\pi=e\cdot\pi$ 是乘积，$e^\pi$ 是幂；$e^\pi$ 的超越性由 Gelfond–Schneider 定理早已给出；$e\pi$ 的超越性来自 $e,\pi$ 的代数独立。
- **Schanuel 的用法**：证明五个常数 $e,\pi,\log\pi,e^\pi,\pi^e$ 代数独立时用了三次 Schanuel：对 $(1,i\pi)$、$(1,i\pi,\log\pi)$、$(1,i\pi,\pi,\log\pi,e\log\pi)$。
- **两种误差**：$G$ 被 $2^q$ 整除，$L$ 的 Frobenius 范数小，中间 $Z$ 是分母为 $2^b$ 的二进张量；$b_n/q_n\to0$ 是关键比例。
- **证明分层**：留数造整数向量、平均消失阶排除坏情况；ATG 与 Adelic 比较是发动机，不是 $e+\pi$ 无理的直接证明。
- **Lean 边界**：Comparator 文件含 `sorry`；不覆盖 ATG 一般张量界、Adelic 比较、Monodromy 定理等。
- **习题改造**：原第 3 章一道题依赖第 4 章“代数整数/范数”，必须替换；定理 2.5 的证明移到习题 2.3；解答全部另起一页。
- **超链接坑**：`\phantomsection` 不会自动把 `\ref` 的编号改成定理编号，必须显式设 `\@currentlabel`；批量“第 X 章”替换要绕过“上一本第 X 章”与 `\markboth`。

更细的案例账本见 `references/evidence-ledger.md`。

## Skill 文件地图

```text
preprint-math-reader/
├── SKILL.md
├── README.md
├── LICENSE
├── manifest.yaml
├── references/
│   ├── evidence-ledger.md
│   ├── book-architecture.md
│   ├── exercise-design.md
│   └── latex-hyperlink-qa.md
├── templates/
│   ├── chapter-contract.md
│   └── preamble-snippets.tex
└── scripts/
    └── verify_pdf.py
```

使用顺序：先读本文件 → 做证据账本（`references/evidence-ledger.md`）→ 设计章节（`references/book-architecture.md`）→ 写正文与习题（`references/exercise-design.md`）→ 加 LaTeX 与链接（`references/latex-hyperlink-qa.md` + `templates/`）→ 跑 `scripts/verify_pdf.py`。

## 验收清单（总表）

- [ ] 论文版本、定理编号、证据状态已固定。
- [ ] 章节主线清楚，每章三问首尾呼应。
- [ ] 每个定义前有例子，重要定理前有猜测。
- [ ] 至少 3 处 Parker 式错误推理。
- [ ] 所有文字示意均标注；所有图是 TikZ 真实图。
- [ ] 证明无“显然/易得/同理”。
- [ ] 每章 5–6 道习题，只依赖本章及此前内容；难题有提示/分步。
- [ ] 每章解答另起一页，解答完整。
- [ ] 章节/定理/定义/推论/习题/解答/网址链接可点击且目标正确。
- [ ] `\ref` 编号与链接目标一致。
- [ ] 纸张尺寸、字体嵌入、书签、溢出、未定义引用全部通过。
- [ ] 预印本与 Lean 诚实条款完整。
