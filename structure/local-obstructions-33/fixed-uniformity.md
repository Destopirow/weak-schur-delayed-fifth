# Sharp witness size for merging weak sum-free sets with anchor omissions

This is a short application of the classical Bollobás set-pairs inequality,
not a new proof of an unrestricted weak Schur number. No computer search,
reconfiguration theorem or 207-colouring classification is used.

## Statement

Fix integers r ≥ 2 and k ≥ 0. Call a finite set of positive integers
*weakly r-sum-free* if it contains no r distinct summands and their sum.
Let B and C be two such sets, not necessarily disjoint. We may discard
up to k **anchors** from B, but no member of C. An obstruction means
that every allowed choice H ⊆ B leaves C ∪ (B \\ H) not weakly r-sum-free.
A witness is a subset C' ⊆ C which is itself an obstruction for the same B,k.

If b = |B| ≤ k there is no obstruction. For b > k, the sharp worst-case
minimum witness size, ranging over all B,C of this kind with |B| = b
and allowing arbitrarily large finite intervals, is

    h_r(b,k) = max { (r+1−j) binom(k+j,j) : 1 ≤ j ≤ min(r,b−k) }.

In the upper bound one may even replace b by |B \\ C|. For the usual
weak Schur triples (r = 2), when b ≥ k+2 this simplifies to

    h_2(b,k) = max { 2(k+1), (k+2)(k+1)/2 }.

In particular at k = 2 the general answer is six. For the particular
35 anchors in the 207-word census, the independently checked obstruction
table gives four instead. The improvement is a property of those anchors,
not just a consequence of their number or the size of [207].

## Proof of the upper bound

For every forbidden configuration T in B ∪ C put e = T \\ C.
The sets e lie in B \\ C and have size between 1 and r: neither B nor C
alone contains a configuration. The problem is exactly whether these
edges can be hit by at most k points. Omitted anchors in C do not help.

If there is no such hitting set, take an inclusion-minimal subfamily F
of edges with no such hitting set. For each e in F, there is a set H_e
of at most k points hitting all the other edges. It cannot meet e, and
its size must be exactly k (otherwise adding any point of e would
suffice). It may be chosen inside B \\ C. Thus j = |e| ≤ |B \\ C|−k.

In a uniformly random order of B \\ C consider the event that all of e
precedes all of H_e. Its probability is 1/binom(k+j,j). Two different
edges e,f give disjoint events: points of e ∩ H_f and f ∩ H_e would
have to come in opposite orders. Consequently

    sum_{e in F} 1/binom(k+|e|,|e|) ≤ 1.

This is the standard permutation argument for the
[Bollobás set-pairs inequality](https://doi.org/10.1007/BF01904851).

Choose one originating T_e for every e in F and retain in C' all the
members of T_e ∩ C over these choices. Any k omissions still miss some
edge e, leaving the whole T_e in the merged set. The size of C' is at
most the sum of r+1−|e| over F. Multiplying the displayed inequality
by h_r(b,k) bounds this sum as claimed. The upper-bound argument also
works for two independent sets in any hypergraph of rank at most r+1.

## Attainment by integer sum configurations

Fix one allowed j. Choose b different powers of a base m > r as B
and designate k+j of them as A. For each j-subset e of A take
r−j new powers P_e of the same base, private to e and distinct from all
anchor powers. Put in C all these private powers and, for each e, the
single integer s_e obtained by adding the r powers of e ∪ P_e.

In B ∪ C the only forbidden configurations are precisely these displayed
sums. Indeed each available integer has only 0 and 1 as base-m digits
and digit sum 1 or r. Adding r of them produces no carry. An output in
B ∪ C must therefore have digit sum r and the r inputs must all be
powers. Its support then specifies exactly the inputs. In particular
B and C separately are weakly r-sum-free, and the anchors outside A
are harmless.

After k omissions at least j points of A remain, so their sum
configuration survives. Conversely, remove any one point of C; it belongs
to a unique displayed configuration, say that for e. Omit the k anchors
A \\ e. No other j-subset of A survives, and the configuration for e
is now broken. Thus C is inclusion-minimal and has size
(r+1−j) binom(k+j,j). Taking a maximizing j proves sharpness.

## A small six-point example

Even with b = 35 inside [145] one may take

    B = {4,7,10,16} ∪ {55,58,61,...,145},    C = {11,14,17,20,23,26}.

The only forbidden triples in their union are the six distinct pair sums
of the first four anchors. Omitting two anchors cannot eliminate them
all. Remove any one member of C, then omit the two low anchors not
in its defining pair. This makes the union weakly sum-free. The small
standalone script sharp.py checks both claims directly. There is no
assertion that either set is an entire colour class in a full word.
