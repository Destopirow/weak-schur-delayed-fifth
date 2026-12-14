# Complete 59-term monochromatic progression reduction for lengths 202–231

## Statement and scope

Let a weak five-word colour [1,N] with no same-colour x,y,x+y for x<y. Throughout this note **202 ≤ N ≤ 231**. Suppose an arithmetic progression A of 59 terms has one colour c. Then the step is 1 or 2; in the latter case A is exactly the odd sites from 61 through 177. The following list gives an exact disjunction of four-colour tests, for each N separately. Here all listed sets are subsets of [1,N]; old means not c.

For each item take the stated A and extras X. Test whether [1,N] minus (A union X) is weakly four-colourable. Such a test is positive if and only if a full weak five-word with c set equal to that particular A union X exists. Whenever a word has A monochromatic, its actual c set is contained in at least one listed set with the same A. Thus this enumeration does not suppose the original c set was maximal. It does not claim that any test, or its negation, has been solved.

For step 1 write A=[a,a+58]. In all rows require a+58≤N.

* a=58, X empty.
* N−118≤a≤101, X={59}.
* 120≤a≤161, X={59,a−60}. Require a≤130 or a even.
* 121≤a, X={59,60,a−61}.
* a=y+64, y=65,...,73, X={62,63,y,y+61,y+125}.

For step 2 take A=61+2[0,58] and X={118,120,122}.

In particular at N=208 these are respectively 1,12,21,30,9,1 distinct tests, **74 total**. At N=207 there are 73. As an immediate necessary condition at any length in the stated range, a 59-term AP would have a colour absent from the first 57 positions.

## Dependencies

Use the previously verified results [M(62)=196](../../README.md) and [E(65)=190](../../parity/delayed-fifth-even/README.md) (first 65 even sites), the [PUNCTURE classification](../any-single-gap/README.md) at 101 (a single missing site must be 1 or 4), the [Late69](../ap60-local/AP60-local.md) and [Late73](../ap61-global/AP61.md) exclusions (at most one, respectively two, missing sites, all at indices ≥60), and [W58/V61](../ap60-local/W58.md). The last says that for a weak four-word W on [58], there is no word V on its alphabet with 61 positions lacking each same-label V_i,V_j,W_{j−i} at i<j, j−i≤58. We also use the [exclusion of step 1 and step 2 length-60 monochromatic progressions](../ap60-local/README.md) at every N≥197 and the known value WS(4)=66, attributed to Blanchard, Harary and Reis (2006); see also [Eliahou et al.](https://idus.us.es/server/api/core/bitstreams/92f73bd8-e7ff-4877-925d-4652c2eca02b/content#page=7). These are verified upstream theorems, not conjectures.

For consecutive old [1,58], W58/V61 rules out a consecutive old run of 61 starting at ≥59: the smaller position exceeds the tested lag. For old multiples of 3 through 174, it rules out 61 old signed positions |b+3j| with j consecutive, 3 not dividing b, whenever they fit. Indeed the signed positions are distinct after taking absolute values. At index gap h their sum or difference is 3h, and neither position is a multiple of 3; there is no equal-summand exception.

## Step 3

Larger steps cannot fit since 1+58·4=233. For A=a+3[0,58], a≤57, a cannot be a multiple of 3 by adding the first two terms. The first 58 multiples of 3 are old by differences. If a≤5, the 61 distinct-pair sums 2a+3,2a+6,...,2a+183 fit and are an old track, impossible. For a≥6 suppose q=3k of colour c with 59≤k≤67. Then |a+3j−q|, j=0,...,58, are old: neither q=2(a+3j) nor 2q=a+3j is possible modulo 3. The two preceding signed positions q−a+3, q−a+6 are positive, at most q≤N, and are sums of distinct members of A. Indeed q≥177≥3a and those positions are congruent to 2a modulo 3, within [2a+3,2a+345]. This is a forbidden 61-track. Consequently the first 67 multiples of 3 would be old, contradicting WS(4)=66.

## Step 2

An all-even A would need first site ≥116 by summing the first two, hence last ≥232. For an odd A write its odd indices as [s,s+58], where index i denotes 2i−1. Here s≤58. Even index j means site 2j. By differences, even indices [1,58] are old; by distinct sums so are the in-range indices [2s,2s+114]. For s≤30, at most index 59 of the first 101 even indices remains, impossible by PUNCTURE.

For s≥31 let 2r−1 be the first c position. It is odd with r≤31 by M(62) and the old even indices. If r<s, differences and sums give the further old even indices [s−r,s−r+58] and [s+r−1,s+r+57], truncated to range. The first joins [1,58]; the second joins [2s,2s+114]. Between the two there are at most max(0,2r−60)≤2 indices, all ≥60. Late73 rules this out.

Thus r=s=31. The only possible even c indices are 59,60,61. At least two are required by PUNCTURE on the first 101 even indices. No later odd c is possible: index 90 would extend A to 60 terms, and any t from 91 through floor((N+1)/2)≤116 has differences from A containing even indices 59 and 60. At least one of these is c, impossible. This proves containment in the stated step 2 set.

## Step 1

By the first-pair sum a≥58. At a=58, all earlier terms are old by differences, and all later terms are old by sums, as 2a+115=231. For a≥59 the first 58 terms are old. Put x=min c; then 59≤x≤62 by M(62). We cannot have x=a, since the 61 sums [2a+1,2a+61] would fit. Nor can x=a−1 by the exclusion of 60 consecutive c. Thus x≤a−2.

**Case x=59.** The whole tail [a+59,N] is old: the intervals A+59 and [2a+1,2a+115] cover it after truncating. For a≥114 the first alone reaches N, and otherwise they meet or are adjacent. Hence a≥N−118. The interval A−59=[a−59,a−1] is old except possibly at 59, the equal-summand exception. If a≤119 this leaves no further low c, and PUNCTURE at 101 then requires a≤101. If a≥120 let y be the largest c below a. Here y>59 by PUNCTURE, y≤a−60 by A−59 and y≥a−61 by the old-run exclusion on [y+1,a−1]. If y=a−60, any further c between 59 and y would sum with y into A: the top is at most 2y−1≤a+58 since a≤173. Only {59,y} remains below A. PUNCTURE requires y≤101, and E(65) disallows odd a>130, since 59, y would both be odd. If y=a−61 the same sum argument excludes any further c strictly between 60 and y. This gives the stated triple set, including 60 even if absent before saturation. Late69 and Late73 have **not** been applied with a hole at 59.

**Case 60≤x≤62.** If a≤2x and a+x≤N−60, then A+x joins [2a+1,2a+115] to give 61 old positions starting at a+x. Indeed a≤111≤x+58. If a≤2x but a+x>N−60, then A−x starts at or below x, ends at least at N−1−2x≥77 and is old except possibly x. Late69 is contradicted.

So a>2x. Put e=a−x−1≥x. The interval [e+1,e+59]=A−x is old, hence e−1 or e is c by W58/V61. If e is c then every position strictly between x and e is old because adding e gives a member of A (the upper bound 2e−1≤a+58 follows from a≤173). Only x,e could be c in [73], contrary to Late73. Thus y=e−1 is c and [y+1,y+60] is old. Every v with x+2≤v<y is old since v+y belongs to A. Late73 forces x+1 also c, with x+1<y≤73. Then z=y+61 is c by the old-run exclusion. For x=60 or 61, the sites 61,y,z would be a forbidden sum, so x=62. The case y=64 also fails since z=125=62+63. This leaves 65≤y≤73 and a=y+64. The sites a−2 and a−1 are old by adding y to 62,63; a+59 and a+60 are old by adding z to 62,63. The interval A+62 reaches N and is old. Only a+61=y+125 is left undecided, giving the listed set.

## Saturation and small check

Each displayed set A union X is itself weak, by the finite literal check in the accompanying script. An actual c set was proved to be a subset of one such set. Recolouring newly included sites c preserves the weak property of the old labels and of c. Conversely a four-colouring of the complement and colour c on the set give an actual full weak five-word. The checker also confirms inclusion-maximality: for every excluded site it exhibits a sum or positive difference of two distinct selected sites which blocks its insertion. A repeated-addend coincidence would only target an already selected site.

Canonical lines are: family tag, step, first site, comma-separated c set, comma-separated old set; fields separated by one space, line ending LF. At N=208 the ASCII manifest has length 54,575 and SHA-256 50725a7a6927b9ca56c244e6b7419b7d3d94acdd06622ba26b904e6302e1ba9d. No SAT search is used.


Run `python3 verify.py` to reproduce every candidate and its per-length SHA-256 without a SAT solver. The [N=208 manifest](N208.txt) is included for reuse. There are 2,364 distinct per-length masks summed over the 30 lengths, with 74 at N=208. The proof is per length, not merely a global disjunction across lengths. The theorem reduces only words containing a 59-term monochromatic progression; even proving all 74 tests impossible would not exclude a length-208 weak five-colouring without such a progression.

**中文摘要：**对 202–231 的每个长度，若有 59 项同色等差数列，公差只能是 1 或 2；公差 2 时只能是 61 到 177 的奇数列。给定 208，全部可能性严格化为 74 个四染色测试。尚未判定这些测试，更未判定一般的 208 染色。

Keywords: WS(5), five-color weak Schur number, weakly sum-free sets, AP59, monochromatic progression, exact reduction, N=208, residual four-coloring.
