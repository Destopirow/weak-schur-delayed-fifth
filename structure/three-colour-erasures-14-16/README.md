# A second exact arbitrary-erasure law in three-colour Schur distance codes

Let W be a weak three-word on [m], i.e. forbid W_i=W_j=W_{i+j} only when i,j are positive and distinct. A track V of length L has at most h blanks, and its occupied symbols belong to the same three-letter palette. For occupied i<j with j−i≤m require not V_i=V_j=W_{j−i}. Blanks keep their indexed positions. Let J₃⁽ʰ⁾(m) be the maximum L over W and V.

**Theorem.** For each m=14,15,16 the entire profile is

    h = 0,1,2,3       18,19,34,37 respectively
    even h ≥ 4        9h+16
    odd h ≥ 5         9h+8.

The even formula also holds at h=2. Thus the sharp upper occupied density on an infinite track for these lag lengths is 8/9. It is attained by a repeated 16-letter block with two separating blanks. This is a distance-code result, not an estimate for the numerical value of WS(5).

For even h=2k≥2, the complete number of extremal pairs up to simultaneous renaming only is

    2·3^(k+1)+4.

We describe all these pairs below. For m≥17, no even-h pair attains the displayed even formula. We do not give the full profile for these larger m here.

## Upper bounds

For upper bounds it suffices to work with m=14, by prefix restriction. Normalize by order of first occurrence in W. At a fixed W define B to mean a length-18 track with one blank exists, and E to mean a length-36 track with three blanks exists. For any track existence check at a fixed length, allowing at most h blanks is equivalent to allowing exactly h, when h≤L: extra erasures preserve the condition.

These are the only small cases needed for the upper bounds. A stand-alone verifier follows.

1. Of 2,856 normalized W, exactly 111 have property B. No W has a length-20 track with one blank. Indeed it is enough to test this on B: its first 18 positions would give B after a possible extra erasure.
2. No W with B has a length-27 track with two blanks.
3. Exactly four W have E. They are
   00111022022220, 00111022202220, 00111022220220, 00111022222220.
   None has a length-19 track with one blank, or a length-21 track with two blanks.

Here are the reductions making the checks short. At one blank reverse to put it in the first half when enumerating B. At two blanks p<q in a track of length L, the one-blank bound 19 gives p≥L−19 and q≤20 by looking at the intervals after p and before q respectively. Reverse to assume p+q≤L+1. At three blanks in length 36, split at the middle blank. Each half has one blank and has length at most 19. After reversal their lengths are (16,19) or (17,18), so W necessarily has B. Enumerate all singleton positions that work in the two halves, then test each pair jointly, including every lag constraint across the deleted middle position.

With b actual blanks, include the exterior marks at 0,L+1, and write the successive gaps as g₁,...,g_n, where n=b+1. They sum to L+1. The open interval spanning t consecutive gaps is a track of length their sum minus one with t−1 blanks. In particular every adjacent pair sums to at most 20 by check 1. A full track has length at most 18, by appending a blank. All bounds below refer to actual b; the resulting profile is strictly increasing, so it also bounds at most h blanks.

**Outside B.** Each pair of gaps sums to at most 18. A single gap is at most 17, since 17 occupied positions followed by a blank would give B. Pair the gaps, leaving one singleton when n is odd:

    n even:  L+1 ≤ 9n.
    n odd:   L+1 ≤ 9n+8.

**In B but outside E.** Each triple sums to at most 27 and each quadruple to at most 36, by checks 2 and 3. Even n≥4 is a sum of fours, or of two threes and some fours. Thus L+1≤9n. Odd n≥3 is 3+4t or 5+4t. Use a triple, then a pair if needed, then quadruples. This gives L+1≤9n+2, strictly short of the claimed even-erasure optimum 9n+8.

**In E.** Every pair sums to at most 19, and every triple to at most 21. For n=3 this gives 21, and for n=4 the two pairs give 38. For n≥5 use triples, and one pair if n leaves remainder two. With remainder one, use two pairs in place of the final four gaps; now n≥7 and at least one triple is used. In each case the sum is at most 9n, since a triple saves six compared with 9 per gap and a pair costs at most one extra.

This proves the upper bounds, including 37 at three blanks. At n=1,2 use the universal bounds 18 and 19 directly.

## Constructions and even-erasure census

In the following examples truncate W to any required length 14 through 16. A dash denotes one blank.

    b=0   W=001011120222202221110     V=011120222222021110
    b=1   W=00101110220222202212101   V=0-11102222022220111
    b=3   W=001110220222201110        V=01110222022201110---01110222022201110

For b=2k≥2 take W=0011022202220110 and use k+1 copies of Y=0111022022201110, separated by pairs of blanks. The length is 18k+16. For b=2k+1≥5 append one blank to this construction; the length is 18k+17. Only adjacent blocks can interact, as nonadjacent occupied sites in different nonadjacent blocks are at distance at least 21. The verifier tests one full seam.

For equality at b=2k≥2 only the outside-B case is possible. Any odd-indexed gap can be the singleton in the partition into pairs and one singleton. Each such gap must therefore be 17. All even-indexed gaps are then 1, by the pair bound and positivity. Consequently the track consists of k+1 full blocks of length 16 with exactly two separating blanks.

Every adjacent pair gives a length-34 track with blanks at 17,18. For these holes the verifier finds exactly three W on [14], and for each exactly three full 16-blocks:

    W₀=00110222022201   W₁=00110222202201   W₂=00110222222201
    Y₀=0111022022201110 Y₁=0111022202201110 Y₂=0111022222201110.

For W₀ and W₂ all nine ordered seams are legal. For W₁ the left block may not be Y₁ and the right block may not be Y₀. Thus for W₁ the two endpoints each have two choices and every internal block must be Y₂. On each of the 22 seams just counted, the only possible extension to lag 15 is the letter 1, then to lag 16 the letter 0. No extension to lag 17 exists. These tests check weakness of W as well as track constraints. The census and strict loss for m≥17 follow. Renaming is already fixed by W, and we do not quotient by reversal.

For the density claim apply the length bound to finite intervals, giving L≤9b+18 uniformly. The limiting upper density of occupied sites is at most 8/9, and the repeated construction attains it.

## Reproducible finite checks

Run `node verify.js` in Node.js, with no packages or external word tables. For a fixed W and blank set, every allowed colour is tried at the next selected occupied position. A choice bars precisely that colour at remaining positions whose lag prescribes it. On a 33-occupied-site test the first colour is enumerated separately to leave only 32 positions in the signed JavaScript bit masks. Forced pruning uses only an occupied position having all three colours barred. The initial weak-word recursion quotients colour permutations by first occurrence and forbids precisely pairs of distinct earlier addends. Expected output:

    2856 778271 2556 111 10272 12 4 22

The intermediate counts 2,556 and 12 refer respectively to the enumerated half-orientation one-blank solutions at length 18 and to feasible (W,blank set) tests among the 10,272 oriented length-36 joins; the latter are not counts of full words.


Run `node verify-independent.js` for a separate conflict-domain implementation, using both orientations for the 36-position splits. It visits 20,544 oriented joins, finds 24 feasible ones, and reconstructs the three middle-hole words and all 22 ordered seams. The prior [orders 9–13](../three-colour-arbitrary-erasures/README.md) theorem has a different profile.

**中文摘要：**三色差距码的约束长度为 14、15 或 16 时，允许任意数量空位的最大跨度已得到精确公式。无空、单空、双空、三空分别为 18、19、34、37；之后按奇偶性每增加两个空位可多延伸 18 格。偶数空位的全部最优型也已分类，不改变五色弱 Schur 数的界。

Keywords: weak Schur distance codes, arbitrary erasures, lag lengths 14–16, sharp density 8/9, exact even-erasure extremizers, block seams.
