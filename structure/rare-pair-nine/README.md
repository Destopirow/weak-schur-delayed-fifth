# At least nine deletions for a weak three-colouring of [208]

**Claim.** If S⊆[1,208] and [1,208] minus S admits a weak three-colouring, then |S|≥9. The deleted set need not itself have any colouring property. Consequently, for any two distinct palette names of a hypothetical weak five-word on [208], the two corresponding classes together occupy at least nine positions. For example a class occurring three times would force each other class to occur at least six times. This is a necessary condition only, not an upper bound on WS(5), not a proof that any such word exists, and not a claim that nine deletions suffice.

## Distance tracks force eighteen hits

The upstream input is the [three-colour arbitrary-erasure theorem](../three-colour-arbitrary-erasures/README.md) at nine lags: for a weak W on [9] with three labels, a track avoiding V_i=V_j=W_{j−i} at occupied pairs, j−i≤9, has length at most 14h+13 when it has at most h≥1 blanks. We use two further small base checks, supplied below:

* A fully occupied track of length 22 against such a W is impossible.
* In a track of length 24 with only one blank it must be in position 11 through 14. For length 25 the two length-24 windows force position 12 through 14.

Let 1≤d≤19. A hit at d means S meets D_d=d[1,9]. Otherwise the colours on D_d form such a W. Use precisely these disjoint physical tracks on [1,208] outside D_d:

* Multiples 10d,11d,... through floor(208/d)d. The lower position in any pair exceeds all tested lags multiplied by d, so distinct addends are guaranteed.
* For 1≤r<d/2 take |r+dj| in increasing integer j from −floor((208+r)/d) through floor((208−r)/d). This covers both residues ±r without repetition. The two absolute values at index separation k have sum or difference kd; in the difference case the lower value cannot equal kd, and in the sum case the two absolute values are unequal since d does not divide 2r.
* For even d take r=d/2 separately, only the positive track r,r+d,... through 208. It is not signed or duplicated. Differences are multiples of d, neither site is, and the equal-addend exception again does not apply.

These rows together with D_d partition [1,208]. At every track position in S put a blank. Each track now obeys the lag rule with the same W. For a track of length L take the conservative deletion demand

    b(L)=0 for L≤21,   b(L)=floor(L/14) for L≥22.

Indeed at L≥22 there is at least one blank, and L≤14h+13 then gives h≥floor(L/14). We take no positive demand on a short track. Sum b over the disjoint tracks. The table gives d, this sum, and the ordered lengths (multiples first; then increasing r, including the self-opposite row last when present).

     1  14   199
     2  13   95,104
     3  13   60,139
     4  13   43,104,52
     5  13   32,83,84
     6  12   25,69,70,35
     7  12   20,59,60,60
     8  10   17,52,52,52,26
     9  12   14,47,46,46,46
    10  11   11,41,42,42,42,21
    11  10   9,38,38,38,38,38
    12  10   8,35,35,35,35,34,17
    13  12   7,32,32,32,32,32,32
    14  12   5,29,30,30,30,30,30,15
    15  13   4,27,28,28,28,28,28,28
    16   7   4,26,26,26,26,26,26,26,13
    17   8   3,25,25,25,25,24,24,24,24
    18   8   2,23,23,23,23,23,23,23,24,12
    19   9   1,22,22,22,22,22,22,22,22,22

Assume |S|≤8. Every sum greater than eight requires a hit. Thus d=1,...,15 and 19 must be hit.

If d=18 were not hit, the eight non-self-opposite signed rows would each require at least one blank and use the entire budget. But a hit of d=9 is a multiple of 9, in either the zero or the self-opposite residue modulo 18. This is impossible.

If d=17 were not hit, all eight signed rows would each have exactly one blank. For r=1,...,4 their length is 25 with j=−12,...,12; for r=5,...,8 their length is 24 with j=−12,...,11. The position restrictions above give j in {−1,0,1} in the first case and {−2,−1,0,1} in the second. Hence every element of S is at most 29. The required d=15 and 19 hits must now be 15 and 19 themselves. Both belong to the very same ±2 row modulo 17, impossible.

We have proved hits for 1,...,15,17,18,19. No d=16 hit is presumed.

## Small exact covering certificate

Each of 11,13,17,19 needs a dedicated site, distinct from all hits for other required indices. In fact if p is one of these primes and ip=jd with 1≤i,j≤9 and d another required index, then p divides d because p>9. But 2p>19.

For the remaining indices 1,...,10,12,14,15,18 at most four sites are left. Branch on the smallest uncovered d and try d,2d,...,9d. Stop at depth four. There is no solution with three or fewer sites. After sorting and deduplication the entire four-site list is

    {6,30,36,56}  or  {6,28,30,72}.

This alone excludes |S|≤7. For eight sites the complete candidate list therefore has only 2·9⁴=13,122 choices. For each, greedily select points from 0 through 208 in increasing order, skipping any point at a distance in S from an already selected point. The smallest resulting set has **36 points**. Every positive difference between selected points is old. This is not an optimization assertion: the explicit greedy sets are witnesses.

## Why even 32 selected points are impossible

For completeness a three-colour weakly sum-free difference set allows at most 31 points; no larger external difference-set theorem is needed. Let X be the selected integer points; only their positive differences need be coloured. Fix one or more anchors a_i in X, each to the left of all candidate points y in X, requiring the distance y−a_i to have a prescribed label c_i. Let these anchor labels be distinct, leaving f unused labels. The number of candidates is at most B(f), where B(0)=2 and B(f)=2+f B(f−1).

Indeed let p be the least candidate. A later candidate z with distance z−p of anchor colour c_i must satisfy z−p=p−a_i, since otherwise z−p,p−a_i and their sum z−a_i form a forbidden weak triple. Two exceptional z_i=2p−a_i and z_j=2p−a_j would give the same distance z_i−a_j=z_j−a_i two different colours. Thus only one candidate beyond p can use a previous colour on this gap. For each unused colour add p as an anchor. This proves the induction using only distances actually present. Finally take the least element of X as the first anchor and partition all others by its gap colour, so |X|≤1+3B(2)=31. This contradicts the greedy witnesses.

## Stand-alone checks

Run `node verify.js` with no packages or external tables. Expected output: 27558 356158 13122 36. The additional base checks enumerate every normalized weak W9. At length 22 all positions are occupied; at length 24 try the first ten blank positions, as reversal treats the last ten. Each colour choice at a position bars the same colour precisely at the other positions with the prescribed lag. All three options not yet barred are tried. The covering section checks the physical partition and the table, then generates both cores and all candidate packs.


The slower separate `node verify-independent.js` derives tracks from their physical residues, assigns colours in chronological order, branches on a different cover ordering, and rebuilds each explicit packing using its actual pairwise differences. The dedicated reviewer also checked 29,253 physical distinct-addend triples, all 13,122 packs and the two cores by separate enumeration. The stated lower bound is nine, not an assertion of sharpness.

**中文摘要：**在 1 到 208 中至少删去 9 个数，剩下的数才有可能弱三染色；被删集合本身不需要能用两色染。故任何潜在的 208 弱五染色中，任意两个颜色类合计至少出现 9 次。尚不知删 9 个是否可行，也未改五色弱 Schur 数的界。

Keywords: weak Schur number, N=208, rare colour pairs, weak three-colouring after deletions, exact hitting-set certificate, difference packings, at least nine deletions.

The lower bound has since been [raised to ten](../rare-pair-ten/README.md) by treating all 16 hit/miss cases with nine deletions.
