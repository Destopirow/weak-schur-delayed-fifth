# At least ten deletions for a weak three-colouring of [208]

**Theorem.** If S⊆[1,208] and [1,208] minus S admits a weak three-colouring, then |S|≥10. No colouring hypothesis is imposed on S itself. Consequently, for any two distinct label names of a hypothetical weak five-word on [208], the two corresponding classes together occupy at least ten positions. A class occurring three times would force each other class to occur at least seven times. This does not assert existence, sharpness, or a new numerical bound on WS(5).

## Disjoint physical tracks and mandatory hits

The upstream input is the [three-colour arbitrary-erasure theorem](../three-colour-arbitrary-erasures/README.md) at nine lags: for a weak W on [9] with three labels, a track avoiding V_i=V_j=W_{j−i} at occupied pairs, j−i≤9, has length at most 14h+13 when it has at most h≥1 blanks. We use two further small base checks, supplied below:

* A fully occupied track of length 22 against such a W is impossible.
* In a track of length 24 with only one blank it must be in position 11 through 14. For 24≤L≤26, sliding the length-24 windows forces a singleton blank into positions L−13 through 14; every such window contains it by the first check.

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

If at most nine points could be deleted, pad S arbitrarily to exactly nine. The restricted colouring still works. The table shows that d=1,...,15 must each be hit. For each d=16,...,19 not hit, all non-self-opposite signed rows have lengths 22 through 26. Each such row must have at least one blank. A singleton blank is permitted only in the interval L−13 to 14 when L≥24; the test below imposes no location restriction for L=22,23.

## Small exact hitting and packing certificate

Split into 16 cases by writing the missed d among 16,17,18,19 as binary flags of weights 1,2,4,8 respectively. Forbid all sites in their D_d and require a hit for every other d through 19. Give an occupied-by-S row position two credits when it passes the singleton location rule, one credit otherwise. Each relevant non-self-opposite row of each missed d requires at least two credits.

The verifier branches on an unmet hit or row, taking each available member in turn and excluding it from all subsequent siblings. This partitions the completions by their first chosen member of the branch set. Two pruning tests are used separately:

1. For uncovered hits J, compute the minimum number of initially available sites needed to cover J, ignoring row conditions and the temporary exclusions. Pick one hit in J, minimize over site patterns covering that hit, remove all hits covered by the pattern and recurse. This is a lower bound on the remaining cost.
2. For each missed d, each still-deficient row needs another site. These rows are disjoint. If d is even and d/2 still needs a hit, add one: its sites are in the zero or the self-opposite residue, outside every counted row. Do not add together lower bounds for different d.

Whenever all conditions are met, an assertion checks that nine sites have already been selected: there is no implicit omission of extensions of a smaller hitting core. The counts for masks 0 through 15 are

    807003,0,34,0,114,0,3,0,28428,0,0,0,3,0,0,0.

For each of the 835,585 sets we exhibit a way to choose 32 points in {0,...,208} whose positive differences avoid S. The first test is modular. For q≤40 and 1≤u≤q/2 set m=floor(31q/209)+1. If every s in S has u s modulo q at cyclic distance at least m from zero, every interval of m consecutive residues pulls back under x↦u x mod q to an allowed point set. Indeed a forbidden difference would have cyclic distance less than m. There are q translated cyclic intervals; each x belongs to exactly m of their pullbacks. The average size 209m/q is greater than 31, so one has at least 32 points. No coprimality is needed. The bit masks in the verifier implement all these tests in parallel by recording 209·distance>31q.

That proves 834,534 sets. For the other 1,051, visit x=u i mod 209 for i=0,...,208, separately for u=1,...,20 until a witness is found. Select a point unless it repeats an earlier selection or its distance from one is in S. A failed greedy order has no negative evidentiary value; every case here actually reaches 32.

## Why even 32 selected points are impossible

For completeness a three-colour weakly sum-free difference set allows at most 31 points; no larger external difference-set theorem is needed. Let X be the selected integer points; only their positive differences need be coloured. Fix one or more anchors a_i in X, each to the left of all candidate points y in X, requiring the distance y−a_i to have a prescribed label c_i. Let these anchor labels be distinct, leaving f unused labels. The number of candidates is at most B(f), where B(0)=2 and B(f)=2+f B(f−1).

Indeed let p be the least candidate. A later candidate z with distance z−p of anchor colour c_i must satisfy z−p=p−a_i, since otherwise z−p,p−a_i and their sum z−a_i form a forbidden weak triple. Two exceptional z_i=2p−a_i and z_j=2p−a_j would give the same distance z_i−a_j=z_j−a_i two different colours. Thus only one candidate beyond p can use a previous colour on this gap. For each unused colour add p as an anchor. This proves the induction using only distances actually present. Finally take the least element of X as the first anchor and partition all others by its gap colour, so |X|≤1+3B(2)=31. This contradicts the 32-point witnesses.

## Stand-alone verification

Run `node verify.js` (ordinary Node.js with BigInt, no imports). This checks the two small base cases, physical coverage, demand sums, complete branching and all packings, using the arbitrary-erasure length inequality as the only upstream theorem. The base checker enumerates every weak W on nine sites up to renaming. At each occupied track position each not-yet-barred colour is tried, and choosing a colour bars exactly that colour at all positions with the prescribed lags. For length 22 all positions are occupied. For length 24 a blank in any of the first ten positions is tested, as reversal treats the final ten. Expected output:

    27558 356158 807003,0,34,0,114,0,3,0,28428,0,0,0,3,0,0,0 1103492 834534 1051


The [earlier nine-deletion lower bound](../rare-pair-nine/README.md) is preserved as a shorter preliminary result. The independent `node verify-independent.js` reconstructs physical tracks by residues, uses a different branching order, explicitly builds pullbacks of modular intervals, and checks remaining point selections against literal differences. It regenerates all 16 counts and all 835,585 cases. The two distance-code base checks are included in `verify.js`.

**中文摘要：**从 1 到 208 删掉 9 个数也不能弱三染，至少得删 10 个；不要求删掉的集合作任何染色。由此，任何假想的 208 弱五染色中，任意两个颜色类合计至少占 10 个位置。尚未证明删 10 个足够，也没有改变 WS(5) 的数值界。

Keywords: weak Schur number WS(5), length 208, ten-deletion lower bound, weak three-colourability, sparse colour classes, modular difference packing, complete case split.

The bound has been [raised to eleven](../rare-pair-eleven/README.md) by a one-hole doubling lemma and sharper three-colour difference packings.
