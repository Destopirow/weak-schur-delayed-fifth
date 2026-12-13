---
title: "An exact length threshold for delaying the fifth colour on even sites"
date: "2026-12-13"
keywords: weak Schur number, parity, delayed fifth colour, even prefix, exact enumeration
---

Define $E(p)$ as the greatest $N\ge2p$ admitting a weak five-colouring of $[1,N]$ whose first $p$ even sites use at most four colours. A weak colouring forbids same-colour $x+y=z$ only when $x\ne y$. We prove
$$E(65)=E(66)=190.$$
The supplied 190-word gives both lower bounds. The property for fixed $p$ is inherited by prefixes of length at least $2p$, so it suffices to exclude $N=191$. No restriction is placed on the first appearance of the fifth colour on odd sites.

## The 66-even prefix

Write $W_i$ for the colour of $2i$. The prefix $W_1,\ldots,W_{66}$ is by hypothesis a weak four-colouring, and it uses exactly four labels since $WS(3)=23$. Place their labels in order of first appearance on evens. The [complete 29,931-word catalogue](../two-odd-colours/README.md) gives a union of permissible colours at each even position. Require those masks and the first-appearance order together with the ordinary weak Schur clauses for the whole interval. The coordinate-wise union is an overestimate: some choices from it may not occur simultaneously in a catalogue word. The complete RUP refutation thus excludes length 191 in every actual case. The formula has 955 variables and 47,659 clauses.

## The 65-even prefix

It remains to consider the fifth even colour appearing first at $W_{66}$. Exactly four colours already occur in the earlier 65 positions, and the new colour is named 4. Normalize the earlier labels by their first appearances on evens. The exhaustive catalogue of weak four-colour 65-words has 574,939 orbits. Grouping by their first 16 normalized positions gives seven groups of sizes 138,916; 409,139; 1,120; 2,744; 8,429; 4,534; and 10,057.

Each branch takes the ordinary length-191 clauses, the even prefix normalization, the union of the appropriate group masks, and the unit specifying $W_{66}=4$. For the largest two groups the following additional pair restrictions apply:

1. If no word of the group has two specified assignments simultaneously on distinct prefix positions, forbid that pair.
2. For a specified prefix assignment, inspect all matching group words. If every such word has two distinct given-colour prefix positions summing to a particular even half-index between 67 and 95, then assigning their colour at that new index is impossible under the specified prefix assignment. Forbid that pair as well.

The second rule refers to sums of two earlier, distinct indices, not to repetitions or to all solutions on a full shifted interval. These restrictions are re-derived by [supports.cc](supports.cc), which branches over every valid equality partition once and canonically renames by numeric position before recording a word. Assigned like-colour pairs update precisely the third positions in weak triples with that pair. The cutoff 95 omits no half-index available at length 191. Both rules give necessary conditions; omitting some of their instances can only enlarge the SAT relaxation.

All seven resulting branches are independently RUP refuted. Together with the branch in which the 66th even position still uses an old colour, this covers the entire length-191 hypothesis at $p=65$.

## Relation to prior work

The small ordinary weak Schur numbers are from [Blanchard, Harary and Reis](https://www.emis.de/ft/19362). The catalogue/symmetry approach is related to the practice of freezing an initial four-colouring in [Eliahou et al.](https://doi.org/10.1016/j.camwa.2011.11.006) and to the [full-interval prefix restriction](../../README.md) in this repository. The restriction here applies only to *even* positions. Nothing here asserts $E(64)=190$, or excludes an unrestricted colouring of length 191.
