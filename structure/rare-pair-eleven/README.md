# At least eleven deletions for a weak three-colouring of [208]

**Theorem.** Write [n]={1,...,n}. If S is a subset of [208] and [208] minus S has a three-colouring with no monochromatic x,y,x+y for distinct positive addends x,y, then |S|≥11. There is no assumption at all on S itself.

Consequently, any two distinct palette names in a hypothetical weak five-colouring of [208] occupy at least eleven positions in total. A class of size three, for example, would require every other class to have at least eight members. The same restriction holds in the first 208 positions of a longer colouring. This does not assert sharpness or change the numerical bounds on WS(5).

**One verified upstream theorem.** We use the [three-colour positive-difference bound, unbounded-diameter version](https://github.com/Destopirow/weak-schur-delayed-fifth/tree/main/three-color-differences/unbounded-28): if the positive differences of an integer point set X admit a weak three-colouring then |X|≤28. We need only its upper bound, not attainability. All other distance-code facts used below are rechecked by the accompanying short verifier; in particular no previously reported numerical erasure profile is assumed.

Suppose at most ten sites can be deleted. Add arbitrary further deletions to make exactly ten, preserving the restricted colouring. Call a deleted value a hole. Put D_d={d,2d,...,9d}. Say d is hit when S meets D_d.

**中文摘要。** 从 1 到 208 中至少删去 11 个数，剩下才有可能弱三染色；不要求被删的数本身能染色。因此，若存在长度 208 的五色弱 Schur 染色，任意两种颜色合计至少出现 11 次。结论不声称删 11 个就能做到，也不改变 WS(5) 的全局范围。

Keywords: weak Schur number WS(5), 208 positions, rare colour pairs, weakly sum-free colour classes, positive difference packings, signed residue tracks, at least eleven deletions.

## Basic track tests

For a weak three-word W on [m] a track V uses the same three labels and blanks, which retain their indexed positions. We forbid V_i=V_j=W_{j−i} at occupied i<j with j−i≤m. The following tests are finite:

1. At m=9 no full track of length 22 exists. A singleton blank in length 24 must be in position 11 through 14, and in length 27 it must be at 14. Here positions are one-based.
2. At m=9 there is no length-41 track with at most two blanks and both its first 14 and its last 14 positions occupied.
3. At m=14 no length-20 track has at most one blank.

The verifier generates every W up to order of first occurrence: 525 at m=9 and 2,856 at m=14. For the full and singleton checks it chooses a vacant position with fewest remaining legal labels and tries each legal label. The bit masks bar that label at exactly the positions prescribed by W. For a singleton it suffices by reversal to place it in the first half including the centre. A full length-20 track in test 3 would also allow an erasure. Test 2 instead uses chronological insertion, with three rolling masks whose nine low bits record the previous occurrences at lags 1 to 9; it allows blanks only in positions 15 through 27. The length-24 check in test 1 is performed as part of the doubling computation below.

Here is the resulting m=9 bound. Mark positions 0 and L+1 in addition to the b blanks of a length-L track; the b+1 successive gaps sum to L+1. Adjacent gaps sum to at most 28, since two overlapping length-27 windows in a span of 28 with one blank would force incompatible positions. Equality forces both gaps to be 14. Any three consecutive gaps sum to at most 42: otherwise the outer two gaps are both at least 15 by the adjacent bounds, and the first two sum to at most 27 by the equality condition. Hence in the corresponding open interval the first 41 sites have no blank in their first or last 14 sites, contradicting test 2. For b≥1 partition the gaps into pairs and, if needed, one triple. Thus L+1≤14(b+1). Including the full-track test, a lower bound for the number of blanks is

    B(L)=0 for L≤21,    B(L)=floor(L/14) for L≥22.

For a single blank in L=24,25,26, sliding the length-24 test gives positions L−13 through 14.

## Disjoint physical rows

For d≤19 not hit, the values in D_d give a weak W on [9] by division by d. The following rows are disjoint and cover [208] outside D_d:

* The multiples 10d,11d,... through floor(208/d)d, with lower member of every tested pair larger than any tested lag times d.
* For 1≤r<d/2 use the signed row |r+jd| in increasing integer j from −floor((208+r)/d) to floor((208−r)/d). These are precisely the two residues ±r. A gap k gives either sum or difference kd. In the sum case the two absolute values are unequal since d does not divide 2r; in the difference case the smaller value cannot equal kd as it is not a multiple of d.
* For even d use the self-opposite residue d/2 only in the positive direction d/2,d/2+d,... . Again its members are not multiples of d.

Put blanks at the holes of each row. The remaining colours then obey the track rule. Here are the summed B demands in increasing d:

    d       1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19
    demand 14 13 13 13 13 12 12 10 12 11 10 10 12 12 13  7  8  8  9

All entries exceeding ten require a hit. In fact d=1 through 15 are all hit:

* For d=8, the three signed rows of length 52 need at least nine holes in total, the positive self-opposite row of length 26 needs one. Its single hole must be at physical 100 or 108 by test 1. This leaves nowhere for the required D_4 hit: outside multiples of 8 it would be in this same row, at most 36.
* For d=12, all ten holes would be required on the five signed rows of lengths 34 or 35, leaving no D_6 hit.
* For d=11, the five signed rows of length 38 would each have two holes and there would be none on the multiples. In particular 11[14] is intact, so use m=14 on each signed row. Its two blanks p<q satisfy q−1≤19 and 38−p≤19 by test 3, forcing p=19,q=20. These are the physical values 11−r,r. All ten holes would be in [10], contradicting the D_13 hit.

## A one-hole doubling lemma

Fix d=17,18 or 19 not hit and a signed row r. Put s=min(2r,d−2r), requiring s≠r and 2s≠d. **If each of rows r and s has just one hole, at physical x and y respectively, then y=2x.** For d=19 the target hole additionally satisfies y≤56.

Here is the small finite check proving the lemma. Use zero-based row indices i. Set a=floor((208+r)/d), b=floor((208+s)/d). Two distinct same-coloured entries i,j of row r forbid their colour at the target index

    k = b−2a+i+j      if s=2r,
    k = b+2a−1−i−j    otherwise,

provided it lies in row s. Indeed the target physical value is the absolute value of the sum of the two signed entries. It is the sum or the positive difference of their absolute values. A repeated-addend exception in the difference case would require that difference to equal a source value, impossible because the two physical rows are disjoint. In particular no implicit strong Schur condition was imposed.

Enumerate all one-blank tracks of the required lengths from 22 through 25 with the same W on [9], restoring both orientations. For each source track mark all forbidden target labels by this rule. Reject a source with at least two positions barred in all three labels; otherwise try every target track against its forbidden masks. In every remaining pair with blank indices h,g, substitution of i=j=h into the **index formula only** gives k=g. No colour constraint was applied to an equal pair. This geometric identity proves y=2x. For d=19 all rows have j from −11 to 10; the check also gives 8≤g≤13, hence y≤56. Work is shared only for identical tuples (source length, target length, sign, constant in the index formula). The eleven distinct tuples in order of first occurrence have surviving pair counts

    11564,8715,9589,630,87382,15300,15300,21527,13594,63777,63777.

## Why 17, 18 and 19 must all be hit

* **19.** The nine signed rows each require a hole, so at most one has more than one. Doubling the residue up to sign runs round the cycle (1,2,4,8,3,6,7,5,9). There are eight consecutive singleton rows. Their holes would run x,2x,...,128x, contradicting the target bound 56.
* **18.** Each of eight signed rows requires a hole and D_9 requires another outside them. Thus at most one of the eight rows is nonsingleton. Each of the triples of rows (1,8,2), (2,7,4), (4,5,8) requires a nonsingleton: the first two rows double into the same third row, and distinct source holes cannot both double to its unique hole. The three triples have empty common intersection. No use of the exceptional row 6 doubling into itself is made.
* **17.** The cycles are (1,2,4,8) and (3,6,5,7). Each requires a nonsingleton since strict doubling cannot go round a cycle. Each of the eight signed rows requires a hole, leaving exactly one double per cycle and three consecutive singletons per cycle. By the length-24 and length-25 singleton rule any singleton is at a physical value at most 29 (the signed row starts at j=−12). The two triples must therefore be x,2x,4x and y,2y,4y with x∈{1,2,4} and y∈{3,5,6,7}: their starting values are at most seven and belong to their respective cycles. None of these six sites can hit 11,13 or 19. Those three hits take three further distinct sites and cannot hit any of 10,12,14,15,18: a prime above nine must divide the base d of any D_d containing its multiple. Only one site remains. For y≠7 both 14 and 15 still need hits, impossible since their least common multiple is 210. For y=7 the still-required 10,12,15,18 have least common multiple 180, larger than every member of D_10.

## From the last two cases to 29-point packings

It remains to handle d=16 missed and all d hit. We produce 29 distinct integer points in {0,...,208} with every positive difference outside S. Their differences inherit the supposed weak three-colouring, contradicting the verified upstream theorem.

Both enumeration routines use the following elementary finite cover bound. For a mask J of unmet hits, take any one unmet hit and minimize 1+cost(J minus the hits of x) over the initial site patterns containing it, with cost(empty)=0. This gives the least number of sites needed if row restrictions and later exclusions are ignored. At a branching requirement choose each available site in turn; exclude that site from subsequent siblings as well as the current child and restore the exclusions on returning from the entire requirement. This partitions completions by their first chosen member in that branch list. Any cost already exceeding the remaining slots certifies a prune.

### Missing 16

Exclude D_16 and require the other eighteen hits. The seven signed rows at d=16 have length 26 and each needs a hole. A singleton must be at one of the physical values r,16−r, so assign two credits to a hole at most 15 in its row and one to every other hole there. Requiring two credits in each row implements exactly this necessary test. Branch on any unmet row or hit. Besides the cover cost above, count each deficient row once and add one if 8 is not yet hit: D_8 lies outside these seven rows. Take these bounds separately, not their sum.

The search has 208,642 visits and 3,016 complete candidates. It explicitly checks at every successful leaf that all ten sites have been chosen, so there is no untested extension of a smaller satisfying core. Each case yields 29 points by the ordinary increasing greedy order below.

### All nineteen hit

Take one representative of D_p for each p=11,13,17,19. These four disjoint sets are disjoint also from every other D_d under consideration: p>9 would have to divide d. The six remaining sites therefore hit every other D_d. Branch on these other hits first, with six slots. We obtain 123 terminal branches of size five and 17,387 of size six, none smaller. Extend every size-five branch by each still-available site, giving 41,450 six-site bases in total. Combining each with all 9⁴ prime representatives covers all possibilities. The list can overcount; a trial with a duplicate representative and filler causes no problem, since we only have to avoid the displayed distances. There are 271,953,450 trials before the modular test.

For 2≤q≤40 and 1≤u≤q/2, gcd(u,q)=1, put m=floor(28q/209)+1. If every trial distance t satisfies

    209 min(ut mod q, q−(ut mod q)) > 28q,

then every set of points mapping under x↦ux mod q into a cyclic interval of m consecutive residues avoids those distances. Indeed differences inside the interval have cyclic distance at most m−1. Averaging over all q translated intervals gives mean size 209m/q>28, hence some interval provides at least 29 points. This is a sufficient test only.

The sieve implements all 9⁴ tuples simultaneously. A bit position with base-nine digits j_0 through j_3 starting at the least significant digit denotes representatives p_i(1+j_i) for primes in the order above. The i-th digit stays constant for blocks of 9^i bits and repeats every 9^(i+1). The geometric-series mask in the verifier sets exactly the blocks for a given digit. For each modular test intersect the four sets of allowed digits. Remove the resulting tuples only when all six base values also pass that same test. The 163,413 remaining trials are decoded and tested individually.

### Direct greedy witnesses

For u=1,2,...,20 in turn visit x=ui mod 209, i=0,...,208, accepting x if new and its distances to the preceding selections avoid all trial values. This order need not be a permutation: failure has no negative evidentiary value. Every trial actually reaches 29; the verifier then independently checks all 406 pairwise differences and distinctness in that witness. In the all-hit case the first successful multipliers 1,2,3,4,8 occur respectively 163371,15,13,13,1 times. This completes the contradiction.

## Complete replay

Run `node verify.js` ([source](verify.js)) with Node.js (BigInt; no imports, external data or solver). The code recomputes all finite checks above except the cited unbounded three-colour positive-difference theorem. Expected output:


    [[27558,485469,837980,724072,[14,13,13,13,13,12,12,10,12,11,10,10,12,12,13,7,8,8,9]],[11564,8715,9589,630,87382,15300,15300,21527,13594,63777,63777],[3016,208642],[163371,15,13,13,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0]]


## Independent checks

A separate verifier recomputes all eleven doubling-table counts using physical absolute sums, validates each of the 29,253 nearby pairs in the residue covers, and checks the deletion branch independently. The second verifier uses a different branching order, rebuilds the cyclic rules explicitly, and independently supplies a valid 29-point set in every residual branch. Both are standalone GCC C++17 programs with assertions enabled:

```sh
g++ -O3 -std=c++17 verify-ws5-eleven-doubling-audit.cpp -o verify-doubling
./verify-doubling
g++ -O3 -std=c++17 verify-ws5-eleven-cover-audit.cpp -o verify-cover
./verify-cover
```
