# The Five-Color Weak Schur Number Is at Most 649

**Elementary upper bound: WS(5) ≤ 649.** The [companion computational certificate](computational.md) strengthens this to **WS(5) ≤ 647**. A further [recursive certificate](../recursive/README.md) improves the unconditional upper bound to **645**. None determines the exact value.

[Paper and complete elementary proof (PDF)](note.pdf) · [LaTeX source](note.tex) · [Optional computational cross-check](audit/)

Let B(0)=2 and B(j)=j B(j−1)+2. The proof actually shows that for every k≥3, the color containing 1 occurs at most B(k−1)−1 times in a valid weak Schur k-coloring. The other classes have size at most B(k−1). Hence WS(k)≤2⌊e k!⌋−3; examples are WS(5)≤649 and WS(6)≤3911.

The argument starts from the nested-difference count in [Masbatin's earlier bound](https://github.com/daniel-munro/leaps-in-bounds/blob/main/certificates/weak-schur/weak-schur-5-upper-650.yml). It drops the compatibility requirement between pivots, derives equality conditions for the color of 1 and its shifts by 1 and 2, and rules out equality by looking at two forced entries near the end of the interval. The lower bound 207 comes from the [public 207-element witnesses](https://arxiv.org/html/2611.22032v1#S6).

## Optional computational cross-check

The paper is self-contained; reading or checking its proof requires no software. Separately, the audit generator builds a Boolean relaxation using only the first 14 and last 7 entries at length 650. It is unsatisfiable. To replay the provided refutation, use Python SAT 1.9.dev27 and [drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985):

    python3 upper-bound/audit/make_edge_cnf.py --out edge-649.cnf
    drat-trim edge-649.cnf upper-bound/audit/edge-649.drat -U

This supplementary calculation is not used in the proof. GPT-6.3 Astra found the argument; a separate assistant checked the mathematics and built the audit independently.

## 中文摘要

五色弱 Schur 数的无条件上界由 650 降到 **649**。证明表明：对任意 k≥3，包含数字 1 的颜色类不可能达到旧的单类大小上限。五色情形的已知范围为 **207 ≤ WS(5) ≤ 649**；精确值仍未知。论文是纸笔证明，SAT 证书仅作独立交叉核查。
