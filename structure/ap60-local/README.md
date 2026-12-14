# AP ≤59 at lengths 207–236 and exact 58-lag distance code

**Arithmetic progressions.** In every weak five-colouring of [1,N] for
**207≤N≤236**, every monochromatic arithmetic progression has at most
**59 terms**, for all positive steps. For every N≥197, the bound 59
already holds for consecutive intervals and progressions of step 2.
These are upper bounds only; we do not assert attainment of 59 or decide
whether [1,208] has a weak five-colouring.

**Distance code.** With a weak four-colour prefix of length p, the longest
compatible word has exactly 60 positions for each 58≤p≤66, where
compatibility checks successive-lag colour coincidences up to p only.
All six slices of the complete 58-site catalogue are refuted at 61
by RUP, and the provided witness recovers all the positive endpoints.

对 **207≤N≤236** 的任何弱五染色，同色等差数列最多 **59 项**，
对所有正公差成立。对 N≥197 的任意染色，连续段和公差 2
也至多 59 项。该结果不改变 207≤WS(5)≤641，不宣称 59 项
可达，也不解决 208 的可染色性。此前留下的连续段 [59,118]
实际上只能延伸到 178（有可复算见证）。

[All progression reductions](AP60-local.md) · [Exact 58-lag result](W58.md) ·
[Release with replay data and six proofs](https://github.com/Destopirow/weak-schur-delayed-fifth/releases/tag/ap60-local)

The preceding [all-N AP≤60 theorem](https://github.com/Destopirow/weak-schur-delayed-fifth/releases/tag/ap61-global)
still applies without the upper restriction on N. The current all-step
59-term theorem uses only the narrower range 207–236; in particular
we do not claim the same cap at N≥237.

Unpack the release ZIP and run `sh replay.sh` (DRAT-trim on PATH or
set the variable DRAT). An independent hypergraph census rebuilt the
W58 table and all six refutations; an independent literal deletion
audit also verified Late69. No search limit or experimental SAT result
is treated as a proof.

Keywords: weak Schur number, WS(5), monochromatic arithmetic progression,
AP59, AP60, weak sum-free partitions, n=207, n=208, distance code, 58 lags, RUP.
