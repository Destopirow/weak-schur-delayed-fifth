# 465 local obstructions to joining 33 weak-Schur anchors

Write [207] for the integers 1 through 207. A set is *weakly sum-free* if it contains no three distinct numbers x<y and z=x+y. Consider the 35-site class of frozen anchors B from the [known 207-element recolouring component](../../reconfiguration/single-block/README.md):

    6 10 14 18 36 40 41 44 45 48 49 53 56 60 61 64 65 68 69
    72 73 155 156 159 160 163 164 167 168 172 175 183 184 187 188

## Statement

A weakly sum-free set C⊆[207] can be enlarged by at least 33 members of B, meaning that C∪A is weakly sum-free for some A⊆B with |A|≥33, **if and only if** C does not contain any set from [the list of 465 minimal obstructions](minimal-obstructions.txt). Points already in both C and A count toward |A|. The list has 142 singletons, 182 pairs, 102 triples, and 39 four-element sets. All listed sets are themselves weakly sum-free. There are **no larger minimal obstructions**.

Equivalently, enlarging C is possible exactly when it is contained in one of [136 maximal weakly sum-free classes](all.in) with at least 33 members of B. The numbers of missing anchors for those classes are 0 (one class), 1 (16 classes), and 2 (119 classes).

For example, {1}, {2,161}, {10,162,194}, and {36,37,76,152} are obstructions of sizes one through four. Any proper subset of one of these examples can be enlarged in the stated sense.

## A sharp general bound

For *arbitrary* finite weakly sum-free sets B,C of positive integers, if deleting at most k members of B cannot make its union with C weakly sum-free, some subset of C of size at most max(2(k+1), binomial(k+2,2)) already witnesses the obstruction. This general bound is attained for each k; at k=2 it gives six, whereas the special anchor set above needs no obstruction larger than four. [Self-contained proof and extremal examples](general.md). The [full sharp formula for r distinct summands and a fixed anchor count b](fixed-uniformity.md) replaces this maximum by max over 1≤j≤min(r,b−k) of (r+1−j)·binomial(k+j,j).

## Proof and checks

Every maximal class with at least 33 anchors contains B with some two anchors omitted. For each of the 595 choices of the omitted pair, enumerate every plausible subset of the remaining sites. A site excluded by a weak triple with two anchor points cannot be used. On the remaining sites use the actual induced weak triples on [207] to discard forbidden selections. Across the 595 choices there are 8,075,776 subsets before applying the remaining constraints. Keep exactly the globally inclusion-maximal sets and merge duplicates. The independent verifier does this by explicit include/exclude recursion with direct completion sets for pairs of actual distinct points. It does not impose a class-size bound.

Each obstruction is an inclusion-minimal weakly sum-free set meeting the complement of every one of those maximal classes. The 142 points occurring in no maximal class are singleton obstructions. The 15 points occurring in all classes can never belong to a minimal obstruction. On the other 50 points, process the 136 complements one at a time and maintain the inclusion-minimal weakly sum-free transversals. Extend a current transversal by one site of the next complement only if it does not yet meet that complement, then remove any strict superset of another retained solution. Weakly sum-free sets form a downward-closed family, so this recursion cannot lose a future minimal solution: any weakly sum-free set meeting the next complement extends an old minimal solution by at most one point of the complement. This uncapped computation produces exactly the obstruction file. A separate Boolean check also excludes every unlisted obstruction in all cardinalities.

```sh
python3 -B verify_independent.py
python3 -B census_check.py
python3 -B obstruction_check.py
```

All use the Python standard library. Keep assertions enabled. Read the completed `PASS` messages; no incomplete search is used by the theorem. The independent source and its recorded output are included. The two original verifier inputs `except.in` and `halo.in` also allow checking the complement class lists, but the theorem concerns `all.in`.

## What this does not prove

The result concerns a single set and its possible enlargement using a specified 35-site set, not a complete five-colouring. There is **no claim that every colour in a hypothetical length-208 colouring must contain an obstruction**; that inference would require additional exclusions not used here. The verified unrestricted WS(5) interval remains 207–641.

The anchor set is derived from the established 207-component seeded by the Rowley and Vicenzi constructions. See [Vicenzi et al., *FunSearch and Structured SAT Search for Weak Schur Partitions*](https://arxiv.org/abs/2611.22032) and the earlier [156-site recognition theorem](../../reconfiguration/nine-site-halo/README.md). The fixed anchor set and the growth-to-33 condition matter; the counts are not claimed for other choices of anchors.
