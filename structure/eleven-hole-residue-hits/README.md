# Necessary residue hits for eleven holes in a 208-term weak Schur interval

Suppose the complement of at most eleven positions in $[1,208]$ can be weakly coloured with three colours. For $D_d=\{d,2d,\ldots,9d\}$, at least one position in $D_d$ must be deleted for each $d=1,\ldots,10,12,\ldots,15,19$. The $d=8,10,12$ cases extend the existing distance-track argument; $d=19$ reduces to an exact census and 80 explicit positive-difference packings.

This does not rule out all eleven-hole patterns. It does not imply a twelve-hole lower bound, force hits at $d=11,16,17,18$, or change the unrestricted numerical bounds on $WS(5)$. One tempting stronger distance-track statement with ten lags is false; the companion note records its explicit counterexample so the route is not repeated.

**中文摘要。** 假设从 $[1,208]$ 删除至多 11 个位置后能做弱三染，则上述每个模数的前九个倍数中必须至少删掉一项。本补篇新增模数 8、10、12、19 的必删命中条件，保留一个十阶差距码反例。五色弱 Schur 数的上下界不变。

- [The short arguments for 8, 10 and 12, and the failed ten-lag conjecture](hits-8-10-12.md)
- [The exact argument for 19](hit-19.md)
- Run `node replay.js`, `node replay-independent.js`, and `node ten-lag-witness.js` (no packages). The independent replay derives the 80 cases using propagation along directed residue paths and tests packings by bitset exclusion. Both replays use the previously posted [weak three-colour difference bound](../../three-color-differences/unbounded-28/README.md) and [signed-track doubling lemma](../rare-pair-eleven/README.md).

Keywords: weak Schur number WS(5); 208 positions; eleven deletions; three-colour difference sets; signed residue track; doubling chain; positive difference packing.
