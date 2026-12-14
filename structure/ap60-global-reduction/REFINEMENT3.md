# Signed pullbacks for the global AP60 decision: 81 exact tests suffice

This is a redundancy transfer on the [published 104-row manifest](terminal-tests-104.txt) (SHA-256 01c5ef9ef2e871f8551b2d4c7b1717cc766b053fad22990dcb68662709539568, 85,725 bytes). Line numbers are one-based throughout. A row tests four-colourability on its listed old integer set: for each pair x < y in that set with x+y also in the set, the three colours must not all be equal. For the global question of whether any weak five-colouring of [1,N] with N ≥ 197 contains a monochromatic 60-term arithmetic progression, the [established 104-way disjunction](REFINEMENT2.md) is equivalent to the disjunction over just 81 of those rows.

**It is not a reduction separately at each N.** Most deleted instances give implications toward length 238 from larger lengths. No deleted or retained instance is asserted to be UNSAT, and the 39 candidate lengths are unchanged. There is no claim of minimality of the retained set.

## Transfer lemma

The two recipient rows 66 and 68 both have progression 2+4[0,59] in length 238. Their old sets are exactly
    4[1,59] together with |4i+1|, for −59 ≤ i ≤ 59 and i not in H,
where H={0} for row 66, H={1,59} for row 68. The corresponding extra sites of the special colour are 1, or 5 and 237. In particular no site congruent to 2 mod 4 is old. Thus every old weak triple either uses three multiples of 4, or uses two odd sites with indices i<j and the multiple 4(j−i) with j−i ≤ 59. Indeed the two odd sites have a sum and a positive difference, exactly one divisible by 4: it equals 4(j−i), by looking at the signs of 4i+1 and 4j+1.

For a source row at step d whose old set S contains d[1,59], choose an integer b and a sign ε in {−1,+1} with d not dividing 2b. Suppose
    |b+εdi| belongs to S for every i in [−59,59] outside H.
Then the vertex map **from recipient to source** is
    f(4k)=dk,  f(|4i+1|)=|b+εdi|.
Distinct signed-track positions remain distinct after taking absolute values, because a collision for i≠j would force d to divide 2b. None of them meets a multiple of d. For i<j the two images either differ by d(j−i) or add to d(j−i), again according to the signs before taking absolute values. All entries of the image triple are distinct, so there is no equal-addend loophole in either case. Triples of multiples scale directly. Pulling a valid old four-colouring of the source back along f therefore gives a valid old four-colouring of the recipient.

The following table is in the **SAT implication** direction, source to recipient, opposite to the vertex map. It specifies all 23 transfers. A lost pair (i,x) means precisely x=|b+εdi| is outside S; such i must be in H. The only out-of-range losses are source row 86, x=418>414, and row 89, x=416>415. Other losses are extra special-colour sites Q of their source row. A designated hole may discard a perfectly good old site. The last column counts recipient weak triples verified against the literal source sets.

```text
67 -> 68 step 4 offset 1 sign -1 lost [(1, 3)] edges 5917
74 -> 68 step 5 offset 1 sign 1 lost [(1, 6), (59, 296)] edges 5917
76 -> 68 step 5 offset 1 sign -1 lost [(1, 4)] edges 5917
78 -> 68 step 5 offset 1 sign 1 lost [(1, 6)] edges 5917
79 -> 66 step 5 offset 2 sign 1 lost [(0, 2)] edges 5974
86 -> 68 step 7 offset 5 sign 1 lost [(1, 12), (59, 418)] edges 5917
87 -> 66 step 7 offset 1 sign 1 lost [(0, 1)] edges 5974
88 -> 68 step 7 offset 1 sign 1 lost [(1, 8), (59, 414)] edges 5917
89 -> 68 step 7 offset 3 sign 1 lost [(1, 10), (59, 416)] edges 5917
90 -> 66 step 7 offset 1 sign 1 lost [(0, 1)] edges 5974
91 -> 66 step 7 offset 2 sign 1 lost [(0, 2)] edges 5974
92 -> 68 step 7 offset 1 sign -1 lost [(1, 6)] edges 5917
93 -> 68 step 7 offset 1 sign 1 lost [(1, 8)] edges 5917
94 -> 66 step 7 offset 2 sign 1 lost [(0, 2)] edges 5974
95 -> 68 step 7 offset 2 sign 1 lost [(1, 9), (59, 415)] edges 5917
96 -> 68 step 7 offset 1 sign 1 lost [(1, 8)] edges 5917
97 -> 68 step 7 offset 2 sign 1 lost [(1, 9), (59, 415)] edges 5917
98 -> 68 step 7 offset 1 sign 1 lost [(1, 8)] edges 5917
99 -> 66 step 7 offset 1 sign 1 lost [(0, 1)] edges 5974
100 -> 68 step 7 offset 1 sign -1 lost [(1, 6)] edges 5917
101 -> 68 step 7 offset 1 sign -1 lost [(1, 6)] edges 5917
102 -> 68 step 7 offset 1 sign 1 lost [(1, 8)] edges 5917
103 -> 66 step 7 offset 3 sign 1 lost [(0, 3)] edges 5974
```

All implications go directly to rows 66 or 68, which are themselves retained. In total 136,490 image triples pass a direct distinctness and sum test. The remaining lines of the [exact manifest](terminal-tests-81.txt) are 1–66, 68–73, 75, 77, 80–85, 104. There are 68 from step 4, 10 from step 5, and 3 from step 7. Concatenating these lines with their original line endings gives 57,393 bytes, SHA-256 09c311fa2af55ff9b0b68e97cd045a5f8b85a8f689a0e10c0834c1d6454f4f7c. If a deleted row is positive, at least one retained row is positive by the table. The reverse implication for the disjunction follows just by inclusion. No assumptions about individual solver outcomes enter the result.

## Standalone checker

Run `python3 -B check81.py` to check all maps against the pinned original manifest. Add `--emit` to reproduce `terminal-tests-81.txt` exactly. The proof checks actual positive integers and does not assume any SAT solver outputs.

中文：地位较高的 23 个测试经明确嵌入，可用其中两个保留测试代替。全局存在性测试由 104 项减为 81 项，39 个候选长度不变；没有断言这 23 项不可满足。

Keywords: weak Schur number, AP60 decision, signed affine pullback, hypergraph embedding, transfer of satisfiability, exact 81-test disjunction.
