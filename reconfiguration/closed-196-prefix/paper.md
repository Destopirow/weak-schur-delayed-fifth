---
title: "Delayed fifth colours at length 196: a closed component and its exact census"
date: "2026-12-13"
keywords: weak Schur number, closed recolouring component, delayed fifth colour, exact enumeration, size distributions
---

A weak colouring has no monochromatic triple $x,y,x+y$ with
$x<y$. Write $M(p)$ for the maximum length of a weak five-colouring
using at most four colours on the first $p$ **integers**, not
on the even subsequence. The [restricted upper bound at $p=62$](../../README.md)
and the 196 construction of [Eliahou et al.](https://doi.org/10.1016/j.camwa.2011.11.006)
imply $M(65)=M(66)=196$.

**Theorem.** The two extremal families at $p=65,66$ are identical.
After labelling by first appearance, they contain exactly
**5,811,834,458,136,097,782** words. In the graph of all valid
length-196 words on fixed labels, with legal single-position
changes as edges, this normalized family is one full connected
component. The 120 label permutations give 120 disjoint copies,
for **697,420,134,976,331,733,840** labelled words in this family.

## Certified domains and skeletons

The first-65 four-colour catalogue supplies necessary site palettes.
Normalize its labels by first appearance. Starting from ordinary
weak clauses on $[196]$, impose those palettes and normalizations
and require label 4 at 66. The supplied RUP refutation excludes that
branch, proving equality of the two families. Hence label 4 starts
at 67, since $WS(4)=66$. Another refutation shows that from 135
through 196 label 4 occurs at 136 only. Thus 69 has an old label
by $67+69=136$. The sites 69 and 135 are both label 0 in the
normalized classification.

For completeness, write $W=\chi(1),\ldots,\chi(66)$ and
$V=\chi(137),\ldots,\chi(196)$, with $a=\chi(69)$ and
$b=\chi(135)$. The 60-letter word $V$ is a distance code against
$W$: two entries of the same old label at lag $d$ forbid that
label at index $d$ in $W$. Among the 32,714,496 compatible
pairs $W,V$, impose in addition: no $W_i=W_{69-i}=a$
for $3\le i\le34$; no $V_s=W_{s+1}=b$; and not
$a=b=W_{66}$. These are exactly the remaining old-label tests
after resetting 68 and 70 through 134 to 4. The resulting
4-set $[67,68]\cup[70,134]\cup\{136\}$ is weakly sum-free
and is the pattern of the known 196 witness.
The exhaustive [checker](structure.py) leaves exactly 2,306,640
reset skeletons, all with $a=b=0$, from 3,153 prefixes and
1,204 tails.

A third RUP refutation additionally checks the complete set of
site-label palettes at 196: append one clause asserting that some
site uses a label outside its listed palette, and refute. The
83 direct witnesses realize every allowed site-label pair, proving
the palette list exact. A site palette is only a marginal, not a
claim that arbitrary choices of its entries combine freely.

## Connectivity and closure

From any word, replacing 68 and 70 through 134 by 4 one at a time
is legal because the union of all potentially 4-labelled sites
is contained in the known weakly sum-free 4-set. For the resulting
skeletons there are 28 nonsingleton sites. At each step choose a
safe label for every site that has one: no arithmetic triple with
that site has both other palettes containing the proposed label.
The checker finds three layers of sizes 24, 2 and 2. Shrinking
palettes cannot spoil safety, so the updates can be made
individually and every skeleton reaches the same word.

The normalized copies cannot merge: every old label is fixed at
at least two prefix sites across the normalized family, so a
one-site recolouring of a word which still has the prefix
restriction cannot change its normalization. The only possible
exit now is to put label 4 at a site $h\in[1,66]$. But for every
such $h$, two sites above 66 carrying label 4 already differ by
$h$. This follows by propagating pairs of fixed old sites. The
forced 4-sites cover all differences except
$23,24,25,31,36,37,38,39$; for each of those eight, a complete
check of at most three additional sites proves the same fact.
Thus none of the putative outgoing single-position changes is
legal, including into the unrestricted graph.

## Counting and distances

From the exact full palettes (125 fixed positions), safely fixing
66 of 71 variable sites leaves only positions 50, 56, 53, 196
and 193. The valid five-tuples in these positions, in path order,
are
`00110, 02110, 02100, 02101, 02001, 12001`.
To count the fibre for each tuple, create one vertex for each
nondefault choice at the other variable sites. Two choices at one
site conflict. Each arithmetic triple forbids a set of at most
three choices; a default is safe against all original palettes,
so a triple involving a default is never monochromatic.
Remove individually banned choices. Each valid word is uniquely
an independent set in its tuple's conflict hypergraph. Branch by
excluding a vertex or including it and enforcing the resulting
smaller forbidden sets. The recursion factors disconnected
components and tracks the full cache keys. The set sizes sum to
the count in the theorem.

The six default words form an isometric six-vertex path. To reach
its $j$-th vertex from a word over its $i$-th tuple, reset the
nondefault ordinary choices first and then follow the path. These
changes attain the Hamming lower bound: the ordinary nondefault
count plus $|i-j|$. The six eccentricities in path order are
46, 45, 45, 46, 47 and 48.

Weighting a vertex by its change to the count of any one label
gives the exact colour-class size distributions. For normalized
colours 0 through 4 the complete size intervals are
$[17,34],[24,43],[32,46],[38,56],[38,68]$. The maximum
fifth-class size 68 occurs on all and only the 2,306,640 reset
skeletons, supplying a check relating the two enumerations.
The [full tables](data/distributions.json) also give every
distance distribution from the six path vertices.

## Relation to prior work

Eliahou et al. supply the 196 witness and show that fixing
$[67,134]$ as one colour permits length only 194. That fixed-block
statement is equivalent to the four-colour distance-code maximum
of 60 used here; we do not claim it as new. [Rafilipojaona's
special partitions](https://math.colgate.edu/~integers/r39/r39.pdf)
impose different conditions; their census is not a census of all
ordinary delayed-fifth colourings. Here the new scope is
classification, exact counting and one-site closure for *all*
196-site words under the stated prefix restriction, not a
new length-196 construction or an upper bound on unrestricted
$WS(5)$.
