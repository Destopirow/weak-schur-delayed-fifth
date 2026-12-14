# Three named colours occupy at least 56 positions at length 208

In any hypothetical weak five-colouring of $[1,208]$, any three named colours together occupy **at least 56 sites**. Equivalently any two named colours together occupy **at most 152 sites**. More generally, for $[1,N]$ with three named classes occupying $h$ sites,
\[
N\le 2h+98.
\]
A weak Schur colouring forbids a monochromatic $x+y=z$ only for distinct positive addends.

[Proof](PROOF.md) · [Independent audit](AUDIT.md) · [Exact replay](verify-ws5-three-names-56-audit.py)

The proof uses the translated-pattern capacities 32 and 10, an overlap argument on the two remaining colours, and five short arithmetic exclusions at equality. The independent standard-library Python verifier reconstructs the finite boundary cases using a residue-chain dynamic program and enumerates the literal forbidden sums even with an allowed missing site. Run it without `-O`. A separately written [Node.js check](verify-boundary.js) reproduces the five cases by direct residue-chain lengths and checking distinct-addend representations.

**Scope.** This sharpens the earlier necessary [two-colour cap 165](../weak-two-deletion/FIVE-COLOUR.md), but is not claimed sharp. It neither constructs nor excludes a weak five-colouring of $[208]$. It does not change the interval $207\le WS(5)\le641$. The [exact uncoloured deletion law](../weak-two-deletion/README.md) is a separate theorem with a different hypothesis.

中文：若长度 208 存在完整的五色弱 Schur 染色，任意三色合计至少占 56 项，任意两色至多 152 项。只是必要条件，不代表 208 已排除或已构造。

Keywords: weak Schur number WS(5), weakly sum-free colouring, 208, translated-colour capacity, three classes, deletion.
