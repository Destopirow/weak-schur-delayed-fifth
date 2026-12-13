---
title: "The exact seven-run odd-subsequence threshold for weak five-colourings"
date: "2026-12-13"
keywords: weak Schur number, odd runs, exact classification, parity projection, RUP proof
---

## Statement

A weak five-colouring of $[N]$ has no monochromatic triple $x,y,x+y$
with $x<y$. Let $O_i=\chi(2i-1)$ and $W_j=\chi(2j)$. The maximum $N$
for which $O$ has at most seven runs (maximal constant-colour blocks)
is **170**. There are exactly four odd templates and **26,589,898**
full colourings up to colour permutation at this length. Even
labelling (first occurrences along $W$) is used throughout, so the
digits in the templates denote normalized labels, not fixed names.

## Exhaustive projection

Truncation cannot increase the run count. By the [preceding exact
thresholds](../odd-run-budgets/paper.md), at 170 and 171 it suffices
to consider exactly seven odd runs. If the initial $j$ runs end at
odd index $m$, the prefix through actual integer $2m-1$ has at
most $j$ runs. The earlier maxima therefore allow endpoint caps
$67,67,67,76,79,82$ for $j=1,\ldots,6$ (deliberately loose at $j=2$).
A stronger first-run cap is 34: 35 identical initial odds would
forbid their label on even half-indices $1$ through $68$, using odd
pairs at distinct positions. In particular that label could not
appear by even index 67.

Indeed $W$ is itself a weak word and, using
$WS(1),\ldots,WS(4)=2,8,23,66$, the first even appearances of labels
$0,\ldots,4$ occur by indices $1,3,9,24,67$. A constant odd run of
length $p+1$ forbids its label on the first $p$ even sites by taking
differences, so these same five indices are safe upper bounds for
odd-run lengths of the respective labels. For any two odd sites
$i<j$ of one label, forbid it at even indices $j-i$ and $i+j-1$,
the latter only when in range. These restrictions are exactly the
ones with two odd sites.

The [run generator](run-generator.cc) explores all allowed run lengths and colours, maintaining those masks and the run caps. An [alternative position-by-position implementation](enumerate.cc) is supplied for a separate check. For early pruning, greedily choose the earliest permitted
first even appearance of each label subject to strict order; if any
exceeds its bound, later choices cannot fix it. At any position
strictly before such an appearance, some preceding label must be
available. Also every site must have a nonempty palette. All these
tests are necessary for any valid completion and remain necessary
after further bans are added.

Earlier selector certificates prove certain masks impossible as
constraints on the **even word alone**. A longer even word cannot
contain any earlier mask on its prefix: truncation preserves weak
colouring and the order and first-appearance deadlines, since the
certified prefix extends past even site 67. Thus the generator uses
the masks from lengths 153, 159 and 165 without assuming anything
about the run count of the longer word's odd prefix. There are
154,492 and 117,300 odd candidates not yet eliminated at lengths
170 and 171 respectively.

The [coverage checker](check_coverage.py) independently recomputes
the masks directly from each pair of odd positions. Each candidate
mask either contains one of the new exclusion masks (2,307 at 170
and 1,644 at 171), or is one of the four explicitly witnessed masks
at 170. There are no surviving masks at 171. Each exclusion uses a
Boolean selector whose truth imposes its prescribed even bans. The
base has exactly one label per even site, ordered first appearances
and their deadlines, and all even-only weak Schur constraints. One
clause requires some selector. A RUP refutation of this formula
proves every exclusion independently of the odd word. The replay
regenerates and checks both selector formulas and their proofs;
explicit full witnesses are checked by direct enumeration of actual
integer triples.

## Classification at 170

Start from the odd skeleton $4^{34}2^9 3^{24}2^9$. Number the four
gaps **after** those four blocks $0,1,2,3$, from left to right.
Insert a block $1^3$ in three of the four gaps. The list below names
the one gap left empty.

| Gap left empty | Compatible even words |
|---:|---:|
| 0 | 18,065,268 |
| 1 | 1,594,398 |
| 2 | 924,536 |
| 3 | 6,005,696 |

The 34 leading 4-odds exclude 4 from the first 66 even indices,
so each even word starts with one of the 29,931 normalized
four-colour words of length 66 in the earlier [catalogue](../two-odd-colours/README.md).
Extend them by exactly one site at a time through 85; when a
new label is set at position $j$, each later sum with a distinct
previous half-index of that label is forbidden. Two half-indices in
the extension already sum out of range, so only the prefix can
contribute to these new bans. Each state tracks the surviving
templates independently and a complete even word contributes once
for each such template. There are 18,862,467 distinct even words in
the union and 462,268 in the intersection. Summing the four fibres
gives 26,589,898 orbits; five labels are used, so multiply by
$5!=120$ for the labelled count.

## Scope and relation to earlier work

[Eliahou et al. (2012)](https://doi.org/10.1016/j.camwa.2011.11.006)
and [Vicenzi et al. (2026)](https://arxiv.org/abs/2611.22032) use SAT
in the study of weak Schur partitions. The present theorem concerns
a cap on the number of maximal runs of the odd subsequence, not
the unrestricted problem, the number of distinct odd labels, or
a global symmetry constraint. We did not find the seven-run
classification in the weak Schur literature consulted. No claim is
made for the eight-run extremum.
