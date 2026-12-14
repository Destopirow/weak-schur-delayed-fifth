# Exact deletion number for weak two-colour Schur partitions

**Result.** The minimum number of deletions from $[1,n]$ needed to partition the rest into two weakly sum-free sets is zero for $n\leq8$ and $\lfloor(n-3)/5\rfloor$ for $n\geq9$. Weakly sum-free forbids a monochromatic $x+y=z$ only when $x\ne y$. In particular the exact deletion number at 208 is 41. This computes a two-colour extremal function; it does not determine $WS(5)$.

[Elementary proof for $n\geq113$](TAIL.md) · [Finite proof and replay for $n<113$](FINITE.md) · [Corollary for two classes in a full five-colouring](FIVE-COLOUR.md)

**Prior work.** [Men-Chang Hu, *A note on sum-free sets of integers*, Proc. AMS 80 (1980), 711–712](https://www.ams.org/proc/1980-080-04/S0002-9939-1980-0587962-4/S0002-9939-1980-0587962-4.pdf) established the exact strong deletion number $\lfloor n/5\rfloor$, building on Abbott and Wang. In the strong problem equal addends are also forbidden. The classical strong result does not imply the different finite weak correction. For weak Schur-number context see [Ageron et al.](https://arxiv.org/abs/2112.03175).

**Proof overview.** Greedily select four anchors and look at their common one-point extensions. The unique triangle-free two-colouring pattern on five vertices forces every extension distance into the deletion set. A small cyclic difference-set argument then forces a long arithmetic progression of holes. Five short constructions close the unbounded range. The only finite checks are on $n<113$.

**Reproduce the finite check.** Run `node verify-finite.js` or `g++ -O3 -std=c++17 verify-finite-independent.cpp -o verify-finite && ./verify-finite`. The separate C++ implementation omits the JavaScript zero-slack position shortcut and checks the original differences and progressions for every six-point witness. The proofs use no external packages, oracles, or unpublished dependencies.

中文摘要：从 $[1,n]$ 删除若干整数，使余下整数可用两种颜色避开同色且加数不同的 $x+y=z$。最少删除数在 $n\le8$ 时为 0，此后为 $\lfloor(n-3)/5\rfloor$。这与传统强无和集允许考察相等加数的定理不同。另在长度 208 的假设性完整弱五染色中，任意两色合计至多 165 个位置；并未断言五色弱 Schur 数已有精确值。

Keywords: weak Schur numbers; weakly sum-free sets; two-colour deletion; extremal subset of an interval; strong versus weak sum-free; triangle Ramsey argument.
