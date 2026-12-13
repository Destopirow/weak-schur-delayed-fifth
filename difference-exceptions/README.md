# Two exceptional pairs in weakly two-colored positive difference sets

If all but at most two pairs from a finite set of integers have their positive difference in two disjoint weakly sum-free sets, there are **at most ten points**. Sharpness at eleven means three exceptional pairs are necessary and sufficient. Count pairs, not distinct distances. A repeated distance cannot be fresh for one pair and exceptional for another.

Up to translation, positive scaling and swapping the two fresh colors, there are **14 ten-point marked types** with exactly two exceptional pairs: ten with a shared endpoint and four with disjoint edges. This uses the **22 freshly colored eight-point types** (20 uncolored), not an assumption on diameter. Reflections are counted separately.

For ten common starts of **three differently colored shifts** in a valid five-color weak Schur coloring, if exactly two pairs have an old-color difference then their normalized starts are `0,1,3,4,5,6,7,8,9,11`. The old pairs are `(0,9)` and `(1,11)`, of the same color. [A coloring of 1 through 44](witness.py) realizes this shape. This does not change the unconditional numerical bounds on WS(5).

[Proof note (PDF)](note.pdf) · [LaTeX source](note.tex) · [Earlier difference-set rigidity](../difference-rigidity/README.md)

A [matching refinement](matching-two/README.md) classifies the three-shift case with no three disjoint old-color edges, without bounding the number of old pairs.

A [further bounded refinement](matching-three-643/README.md) excludes maximum old matching size exactly three in intervals of length at most 643.

## Replay

Using Python 3.10+ and only the standard library, run these commands from this directory, or copy the files in this directory into a new empty directory first:

    python3 -B eight.py
    python3 -B eight_independent.py
    python3 -B near10_overlap.py
    python3 -B bounded_check.py 22
    python3 -B witness.py
    sha256sum -c SHA256SUMS

The first two programs independently classify eight points. The second also reconstructs the nine-point table. The gluing script reconstructs the ten-point cases by overlapping seven positions and checks the extra three-shift constraints. The fourth script independently tests all 497,365 normalized ten-point position sets of diameter at most 22, finding all 14 marked colored types; this test does not replace the argument covering larger diameters. Finally the 44-position example is checked directly. JSON rows are `[positions, fresh_color_0]` in the eight- and nine-point tables and `[positions, exceptional_pairs_of_zero_based_indices, fresh_color_0]` in the ten-point table.

Prior context: [Bornsztein (2002)](https://doi.org/10.4064/aa101-4-6) and [Eliahou et al. (2012)](https://doi.org/10.1016/j.camwa.2011.11.006) concern classical weak Schur bounds and partitions. We found no matching marked-difference classification in the literature examined. This is a reproducible research note, not a journal-reviewed result.

Keywords: weak Schur number, positive differences, exceptional pairs, weakly sum-free palettes, translated intersections, nine-point extremizers, five-color weak Schur numbers.
