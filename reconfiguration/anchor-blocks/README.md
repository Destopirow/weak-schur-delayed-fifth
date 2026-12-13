# Two monochromatic anchor blocks force the 207 recoloring component

The [Rowley–Vicenzi component](../README.md) has 145 frozen positions. Partition them into five blocks using their original colors in [component.json](../component.json). The block sizes are 22, 35, 22, 36 and 30.

In a valid weak five-coloring of `[1,207]`, if **any two blocks are each monochromatic**, the coloring lies in the known recoloring component up to one global color permutation. No specific color is prescribed for a block and no other positions are pinned. Every pair of blocks contains a Schur triple in its union; therefore the two blocks cannot receive the same color. In a hypothetical valid coloring of `[1,208]`, **at most one block can remain monochromatic**. This does not exclude colorings that split four or more blocks, and does not change the numerical bounds on WS(5).

For any fixed pair of blocks there are exactly 120 times the component count such labeled length-207 words (874,948,561,423,680). Prescribing different labels for the two blocks reduces the multiplier to 6. These are disjoint component copies because distinct global permutations disagree on some nonempty frozen block.

[Proof note (PDF)](note.pdf) · [LaTeX](note.tex)

[Stronger one-exception result](one-exception/README.md): even one total exception across the two blocks does not escape the component.

## Replay

From this directory, verify with Python 3 and [drat-trim at 2e3b2dc](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985):

    sha256sum -c SHA256SUMS
    bash replay.sh

It rechecks each mixed-block triple and all 20 RUP refutations, without running a SAT solver. Ten are for length 207 with the component's orbit forbidden and ten are for length 208 without that restriction. Independently, the length-208 consequence follows from the length-207 cases and the existing verified obstruction to any extension from the component. The script consumes the same [component data](../component.json) that is reconstructed by `python3 ../verify.py`. The supplied encoder was built independently of the generator that produced the refutations.

Related work: [Vicenzi et al.](https://arxiv.org/abs/2611.22032) used prescribed labels and periodicity in a search for good constructions. We did not find a prior unrestricted two-block implication in the sources checked.

Keywords: weak Schur number WS(5), 207, 208, monochromatic anchor blocks, weakly sum-free partitions, single-site recoloring, SAT refutation, RUP proof.
