# 证据账本：预印本、定理编号与 Lean 边界

## 目的

在写正文之前，先把“我们要讲什么”变成一张可核查的账本。账本不是论文摘要，而是记录：

- 结论的**精确出处**（论文、版本、定理编号、源码 label）；
- 结论的**精确陈述**（假设、常数、参数依赖）；
- 本书的**处理方式**（完整陈述、简化陈述、只给思路、只给应用）；
- 证据的**强度等级**。

## 四级证据状态

| 等级 | 状态 | 可以说 | 不可以说 |
|---|---|---|---|
| A | 预印本宣称并给出证明 | “预印本 [X] 宣称证明/给出证明” | “数学界已经公认” |
| B | 仓库文档称已由 Lean 形式化 | “仓库文档将……列入 Lean 形式化范围” | “整个理论都已形式化” |
| C | Comparator 文件固定了陈述，但含 `sorry` | “Comparator 给出精确陈述” | “Comparator 文件就是证明” |
| D | 已同行评审、独立复核 | “已经同行评审/发表” | 在未核实前默认 D |

> 预印本 + Lean 形式化 + 同行评审是三件不同的事。正文必须分别表述，不能合并成一句“已经证明”。

## 固定版本的检查表

- [ ] 记录论文标题、作者/仓库、发布日期、版本说明。
- [ ] 记录访问 URL；能取到 commit hash 时一并记录。
- [ ] 从 LaTeX 源码确认定理编号与 `\label`，不要只看 PDF 目录。
- [ ] 对“简化陈述”明确写出省略了什么条件。
- [ ] 对论文中反复使用的定理，数清使用次数与每次参数。
- [ ] 对 Lean/Comparator，记录文件名、是否含 `sorry`、覆盖/不覆盖清单。

## 案例账本：Schanuel / 算术张量几何

以下内容来自 2026-12-11 发布在 `github.com/openai/math` 的预印本组（仓库目录编号 382）。写作时它们是预印本，未经同行评审。

### 主要论文

| 简称 | 标题 | 本书用途 |
|---|---|---|
| [Schanuel] | *Schanuel's conjecture* | 主定理、推论、微分独立、五常数 |
| [ATG] | *Arithmetic tensor geometry* | 平面谱泛函、两误差界、每份拷贝下界 |
| [Adelic] | *Adelic comparison for tensors and Hodge filtrations* | 阿代尔比较、周期估计的桥 |
| [Monodromy] | *Monodromy and algebraic relations among periods* | 轨道估计、固定线检验、平均消失阶 |

### 核心定理与精确锚点

| 论文锚点 | 本书位置 | 精确内容/注意点 |
|---|---|---|
| [Schanuel, Theorem 1.1] | 定理 1.1 | 对任意 $z_1,\dots,z_m\in\C$，$\operatorname{trdeg}_{\Q}\Q(z_1,\dots,z_m,e^{z_1},\dots,e^{z_m})\ge\operatorname{rk}_{\Q}(z_1,\dots,z_m)$。 |
| [Schanuel, Theorem 1.5] | 定理 5.1 | 微分独立：$w(z_1),\dots,w(z_m)$ 在 $\C$ 上张成空间的维数等于 $\operatorname{rk}_{\Q} z$，$w(z)=\dd z-\dd(e^z)/e^z$。 |
| [Schanuel, Corollary 1.2] | 定理 6.1 | $e,\pi,\log\pi,e^\pi,\pi^e$ 在 $\Q$ 上代数独立；证明用 Schanuel **三次**：对 $(1,i\pi)$、$(1,i\pi,\log\pi)$、$(1,i\pi,\pi,\log\pi,e\log\pi)$。 |
| [Schanuel, Corollary 1.3] | 定理 6.2 | 四指数猜想及其强形式（简化陈述）。 |
| [Schanuel, Corollary 1.4] | 定理 6.3 | 实指数结构 $(\R,<,+,\cdot,\exp)$ 的一阶理论可判定。 |
| [Schanuel, Proposition 2.1] | 第 6 章第 4 步 | 局部像里存在代数子群胚与切向量；只给作用与思路。 |
| [ATG, Theorem 1.1] | 定理 3.1 | 两误差界。简化陈述：$H(\Delta_I(d))=\Delta(I)\log_2 d$；$\alpha=\log_2(1+3\|L\|_F/\|Y\|_F)$，$\beta=b/(b+q)$；$(1-\alpha-\beta)(\mathcal P(Y)-\mathcal P(Z))\le(\alpha+\beta)\operatorname{diam}(S)\log_2 D_Y+\Delta(S)\log_2 3$。 |
| [ATG, Corollary 1.2] | 推论 3.2 | 每份拷贝下界：$\liminf \mathcal P(Z_n)/n\ge w(Y)$；亚指数多个导线乘积之和时至少一项 $\ge nw(Y)-o(n)$。 |
| [Adelic, Theorem A.1] | 定理 4.2 | 阿代尔比较：局部价格、加权平均与高度；简化陈述，标量情形退化为乘积公式。 |
| [Adelic, Theorem H.1] | 第 6 章第 4 步 | 周期估计的比较桥；本书不逐条展开。 |
| [Monodromy, Theorem 6.1] | 第 6 章第 4 步 | 轨道估计；本书只给作用与引用位置。 |
| [Monodromy, Corollary 7.2] | 第 5 章固定线检验 | 只给逻辑形状，不给表示论定义。 |
| [Monodromy, Proposition 7.1] | 第 6 章第 5 步 | 平均消失阶上界；与 [Schanuel, Proposition 6.1] 一起使用。 |

### Lean 证据边界

- 正式范围文档：`lean/docs/382.md`。
- Comparator 文件示例：`Schanuel.lean`、`AlgebraicIndependenceEPi.lean`、`AlgebraicIndependenceExpPi.lean`、`SchanuelDiscrepancies.lean`。
- 这些 Comparator 文件中的 `sorry` 是占位符；文件可以加载/类型检查，但不构成完整证明。
- Comparator 陈述**不覆盖**：
  - ATG 的一般张量界；
  - Hodge 滤过的阿代尔比较；
  - 周期关系的单值定理；
  - 阿贝尔簇的 Mumford–Tate 猜想；
  - 实指数域一阶理论可判定性；
  - Gross 首项公式与 $p$-adic 指数图的局部维数公式，等。
- 可以说：“仓库文档列出若干核心结论已在 Lean 中形式化；Comparator 固定了部分结论的精确形式。”
- 不可以说：“Lean 已经证明了这一整组论文的全部内容。”

### 记号与结论陷阱

1. **$e\pi$ vs $e^\pi$**
   - $e\pi=e\cdot\pi\approx8.5397$ 是**乘积**；本书新结论由 $e,\pi$ 代数独立推出 $e\pi$ 超越。
   - $e^\pi\approx23.1407$ 是**幂**（Gelfond 常数）；$e^\pi=(-1)^{-i}$，其超越性由 Gelfond–Schneider 定理早已给出。
   - Nesterenko 已证明 $\pi$ 与 $e^\pi$ 代数独立；这不是本次预印本的新结果。
2. **$e+\pi$ 与 $e\pi$ 的强度**
   - 新结论不只是“无理”，而是 $e+\pi$ 与 $e\pi$ 代数独立；特别地二者都是超越数。
   - “$e+\pi$ 与 $e\pi$ 中至少有一个超越”只用二次方程就能证明，不能推出“两个都超越”。
3. **“超越数 + 超越数还是超越数”是错的**
   - 反例：$e$ 与 $1-e$ 都是超越数，和为 $1$。
4. **Schanuel 的使用次数**
   - 证明五常数代数独立时是**三次**，不是四次；第一次对 $(1,i\pi)$ 已同时给出 $e,\pi$ 代数独立。
5. **简化陈述**
   - 定理 3.1、4.2 都是“本书简化陈述”；不能把简化版当作论文原定理的逐字复述。
6. **AUX 与 PDF 编号**
   - 交叉引用以 `main.aux` 的 `\newlabel` 为准；不要用 PDF 页码猜编号。

## 写作前的“证据十问”

1. 这条结论的论文、版本、定理编号是什么？
2. 假设是否完整？有没有遗漏“全虚数域”“$b/q\to0$”“$2^{o(n)}$”之类条件？
3. 这是论文原陈述，还是本书简化？
4. 论文给出了完整证明，还是只给思路/引用他文？
5. 仓库文档是否声称 Lean 已形式化？范围是什么？
6. Comparator 文件是否含 `sorry`？
7. 是否同行评审？
8. 有没有容易混淆的记号（$e\pi$ vs $e^\pi$、$\log$ 底数、$\Delta(S)$ 尺度）？
9. 这个结论在整条证明链中处于哪一步？它是否被误写成“直接证明”？
10. 如果读者只记住一句话，哪句话既准确又不夸大？
