# preprint-math-reader

A reusable skill for turning frontier mathematics preprints into rigorous, self-study Chinese math readers.

它把“资料调查 → 证据账本 → 叙事主线 → 章节契约 → 习题设计 → LaTeX/TikZ → PDF 超链接 → 编译验收”串成一套可复用流程。适合：

- 从预印本写中文数学读物、讲义或小册子；
- 把旧讲稿改造成有例子、有三问回收、有错误推理教学的教材；
- 为 LaTeX 教材加入章节、定理、定义、习题、解答与网址跳转；
- 核查预印本状态、Lean 形式化范围与 Comparator 边界。

## 安装 / 使用

把本仓库放到 OpenCode / Agent Skills 的 skills 目录，例如：

```text
<skills-dir>/preprint-math-reader/
```

或直接把 `SKILL.md` 与 `references/`、`templates/`、`scripts/` 提供给 AI。Agent 读到 `SKILL.md` 的 YAML frontmatter 后，会根据 `description` 在相关任务中加载。

## 文件结构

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

## 快速开始

1. 读 `SKILL.md`，确认读者、纸张、语言与交付契约。
2. 用 `references/evidence-ledger.md` 建证据账本：固定论文版本、定理编号、Lean 范围与 `sorry` 状态。
3. 用 `references/book-architecture.md` 和 `templates/chapter-contract.md` 设计主线与章节。
4. 用 `references/exercise-design.md` 写每章 5–6 道习题；解答另起一页。
5. 用 `references/latex-hyperlink-qa.md` 与 `templates/preamble-snippets.tex` 配版式、标签与跳转。
6. 连续编译两遍，再跑验收脚本：

```powershell
python scripts/verify_pdf.py `
  --pdf C:\path\to\main.pdf `
  --tex-dir C:\path\to\book `
  --width-mm 160.4 --height-mm 226.8
```

脚本检查纸张尺寸、页数、书签、链接数量、引用目标、禁用词与编译日志。

## 案例来源

本 skill 沉淀自一本 86 页中文数学读本的调查、写作与改版工作，主题为：

- Arithmetic tensor geometry（算术张量几何）；
- Schanuel 猜想与 $e+\pi$、$e\pi$ 的代数独立；
- $e\pi$ 与 $e^\pi$ 的区分；
- Lean Comparator 的范围与 `sorry` 边界；
- 习题分页与 LaTeX 超链接工程。

案例中的具体定理锚点、常见错误与修复方式见 `references/evidence-ledger.md` 与 `references/latex-hyperlink-qa.md`。

## 许可

MIT License。见 `LICENSE`。
