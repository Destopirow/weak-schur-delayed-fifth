# Stronger 207-anchor exclusions for the weak Schur search

Both results concern the [145 positions fixed in the known length-207 recoloring component](../README.md). They constrain a possible 208-term coloring, without proving that 208 is impossible or changing the bounds on WS(5).

1. **At least 21 anchor disagreements.** Every valid 207 coloring outside the known component's orbit disagrees on at least 21 of the 145 positions, even after choosing the best global permutation of the five labels. A hypothetical 208 coloring must do likewise. This strengthens the earlier 13-position exclusion; it does not establish a witness at distance 21.
2. **Two blocks with at most one exception each force the orbit.** Divide the frozen positions into the original five color blocks. If two blocks each have at most one position outside their own most frequent color, a valid length-207 coloring is in the known orbit. A hypothetical 208 coloring has at least four blocks with two or more exceptions each. No block colors are prescribed. This strengthens the [one exception across two blocks](../anchor-blocks/one-exception/README.md) result.

[Proof note (PDF)](note.pdf) · [LaTeX](note.tex) · [Frozen positions](../component.json)

## Replay

Use Python 3, Bash, sha256sum, tar, gzip and [drat-trim pinned at 2e3b2dc](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985). No SAT solver is needed:

    sha256sum -c SHA256SUMS
    bash replay.sh

The script checks the reconstructed archive, rebuilds all eleven formulas from the frozen-coordinate list, and rechecks the RUP proofs. It runs in scratch space without modifying this directory. The 20-change refutation also passed a separate pinned LRAT checker after DRAT-to-LRAT conversion.

Related work: [Vicenzi et al.](https://arxiv.org/abs/2611.22032) report agreement between 207 constructions and use prescribed positions and periodicity in their search. Unlike that comparison, frozen-anchor separation applies to all solutions outside the specified orbit. We did not find a matching pair of statements in the prior work checked.

Keywords: five-color weak Schur number WS(5), 208, Rowley–Vicenzi, fixed anchor distance, almost monochromatic blocks, RUP, SAT.
