# A global 60-term progression cap for weak five-colourings

**Theorem.** In every weak five-colouring of [1,N] with N≥197, any
monochromatic arithmetic progression has at most 60 terms, for every
positive integer step. A monochromatic 60-term consecutive interval,
if one exists, must be **[59,118]**. The theorem does not certify
attainment of 60. It does not settle whether [1,208] is five-colourable,
and does not change the global bounds 207≤WS(5)≤641.

在长度不小于 197 的任意弱五染色里，同色等差数列最多 60 项，
不限公差。若出现 60 项的连续同色段，位置只能是 [59,118]；
不证明这段能出现，也不改变 WS(5) 的已证数值界。

[Proof, reductions and exact dependencies](AP61.md) ·
[Standalone formula builder](verifyAP61.py) ·
[Reproducible release and RUP assets](https://github.com/Destopirow/weak-schur-delayed-fifth/releases/tag/ap61-global)

The theorem uses earlier checked weak Schur results, including
[W59/V61](https://github.com/Destopirow/weak-schur-delayed-fifth/releases/tag/w59-exact)
and the certified one-hole [108] exclusion. It uses no conjecture,
no numerical upper ceiling on WS(5), and no exhaustive search over
progression placements. The analytic reduction leaves four small
Boolean formulas, all independently rebuilt and checked with zero
RAT lemmas. The 73-site deletion test was independently reproduced
using explicit hypergraph incidences rather than bit shifts.

Download and unpack the release ZIP and run `sh replay.sh` with
DRAT-trim on the path (or set `DRAT=/absolute/path/to/drat-trim`).
The release also contains human-readable replay logs. Formula generation
needs only Python's standard library; no SAT solver is required for replay.

Keywords: weak Schur numbers, weak sum-free partitions, weak five-colouring,
arithmetic progressions, signed distance codes, RUP, certificate,
AP61, maximum monochromatic run, n=197, WS(5), J(4).
