# The two-block result tolerates one exception in total

For a coloring of `[1,207]`, let the defect of one frozen block be the number of positions outside its most frequent color. If **any two blocks have defects summing to at most one**, the coloring already belongs to the known Rowley–Vicenzi recoloring component up to a global color permutation. In particular, both blocks ultimately have defect zero.

A valid coloring of `[1,208]`, if one exists, therefore has **total defect at least two in every pair of blocks** on its first 207 positions. If one block remains monochromatic, each of the other four needs at least two exceptions. This is more restrictive than the [zero-exception result](../README.md), without settling whether 208 is possible or changing the bound on WS(5).

## Proof

Use [the same five frozen blocks and orbit exclusions](../note.pdf) as before. In the union of each pair, there are two vertex-disjoint distinct-addend triples, checked by `encode.py`. If both blocks used the same preferred color, at most one triple could be touched by the single permitted exception. So the two preferred colors are different and may be renamed 0 and 1.

Let `v_i` be the Boolean literal asserting that position `i` in the two blocks has the preferred color for its block. Require the disjunction `v_i ∨ v_j` for every pair of different positions in the union. These clauses allow at most one false literal, exactly the desired relaxation. Include the usual weak Schur clauses and forbid the known component orbit on the frozen positions. For block pair 02, the replay uses two subcases: block 0 is perfect or block 2 is perfect. At most one deviation implies at least one of those two conditions. The resulting eleven formulas are unsatisfiable. The [existing extension obstruction](../../README.md) gives the length-208 conclusion by restricting a putative witness to its first 207 positions.

## Replay

Run `sha256sum -c SHA256SUMS` and `bash replay.sh` from this directory using Python 3, gzip, tar and [drat-trim at 2e3b2dc](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985). The script joins the archive in scratch space, checks its SHA-256, and checks the eleven RUP proofs against formulas independently regenerated from the public frozen-coordinate data. It does not call a SAT solver.

Provenance: this is an extension of the repository's zero-exception two-block result. The literature checked included [Vicenzi et al.](https://arxiv.org/abs/2611.22032); no matching one-exception implication was found. Keyword: weak Schur 208, near-monochromatic frozen blocks, one exceptional position, RUP.
