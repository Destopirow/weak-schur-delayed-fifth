# Saturation of 35 frozen anchors in weak Schur five-colourings

In the fixed alignment of the Rowley/Vicenzi 207 component, take
the particular 35-site anchor set B. We prove that the **only**
inclusion-maximal weakly sum-free set S containing 33 or more
anchors and having a weakly four-colourable complement in [207]
is the explicit 42-site set D.

Consequently, for each colour class C in the original first 207
positions of a **putative** [208] colouring, C must contain one
of the **465 explicit minimal obstructions**, and C can occupy
at most 32 anchors. This applies also on dilations that fit [N].
No recolouring of the original prefix is assumed to preserve its
208th site. This does not decide WS(5) or whether [208] is colourable.

在指定的 35 个锚点中，任何潜在 [208] 弱五染色的每种颜色最多占
32 个锚点；而且每个颜色类必须含有明列的 465 种小障碍之一。
在完整的 [207] 染色上，能并入 33 个锚点的颜色类实际上能并入
任意一组 33 个。该局部定理不改变 WS(5) 的数值上下界。

- [Proof and dependencies](B33.md)
- [465 obstructions](minimal-obstructions.txt)
- [Source, fixed exhaustive cover and replay package](https://github.com/Destopirow/weak-schur-delayed-fifth/releases/tag/b33-saturation)

The package contains 2,007 exhaustive terminal branches: 1,921 native
leaves and 86 RUP proofs. The root's portable build reproduced exactly
2,194,456,127 native node visits; this is a cross-build replay of the
same native algorithm, not a second search design. The RUP inputs were
reconstructed independently and verified. The earlier ONEBLOCK result
and obstruction census are cited; no unresolved conjecture is assumed.

Unpack the archive and run `bash replay-b33.sh` with DRAT-trim on PATH,
or set the `DRAT` variable to its executable path.
Keep C++ and Python assertions enabled. Logs in `audit/` are evidence,
not proof inputs.

Keywords: weak Schur number WS(5), weak sum-free sets, 207-colouring,
208-colouring, monochromatic anchors, Rowley, Vicenzi, exact cover,
minimal obstruction, B33, RUP.
