# No monochromatic 64-term progression from length 197

In **every weak five-colouring of [1,N] with N ≥ 197**, a
monochromatic arithmetic progression has **at most 63 terms**.
This tightens the [earlier structural obstruction](../progression-thresholds/README.md);
it does not claim that 63 is attained at every such length.
It does not determine WS(5) or its numerical upper bound.

[Proof and mathematical reductions](paper.md) · [MathML HTML](paper.html) ·
[Exact thresholds at 194, 195 and 196](../progression-thresholds/README.md).

The independent search eliminates all but six of 3,035 placements.
Those six are excluded by three small RUP refutations and one shared
refutation. A separate RUP proof gives the four-colour distance-code
lemma, including the globally unsupported co-occurrence constraints.
Run `bash replay.sh` with Python 3, Bash, gzip, GNU coreutils,
GCC C++17 and [drat-trim](https://github.com/marijnheule/drat-trim);
set `DRAT_TRIM` to the verifier path if needed. The fibre proofs
use the already certified delayed-fifth-colour upper bound at 197.
