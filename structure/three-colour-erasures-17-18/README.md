# Two competing periods in the complete 17- and 18-lag erasure laws

Let W be a weak three-word on [m]: W_i=W_j=W_{i+j} is forbidden for **distinct** positive i,j. A track V has L indexed positions, at most h blank. At occupied i<j with j−i≤m disallow V_i=V_j=W_{j−i}. Occupied symbols use the same three-letter palette as W. Define J₃⁽ʰ⁾(m) as the greatest possible span L; blanks do not compress the indices.

**Theorem.** Define

    P(h) = 20 floor(h/3) + (17,18,20)[h mod 3],
    Q(h) = 23 floor(h/4) + (18,19,21,22)[h mod 4],

where tuple indexing starts at zero. Then for m=17,18 the complete formula is

    J₃⁽ʰ⁾(m) = max(P(h),Q(h)),    except J₃⁽²⁾(17)=26.

In particular both lag lengths have sharp infinite-track upper occupied density 17/20. For the 18-lag case Q wins for h=0,1,2,4,5,8; from h=9 onward P wins. To check this last comparison it is enough to test h from 9 to 20 since P gains 80 and Q gains 69 after adding 12.

## Constructions

Truncate W to the requested lag length. In each row repeat the indicated period floor(h/t) times, where t is the number of blanks per period, then append the occupied block and the suffix indexed by h mod t.

    P: W=001110220222201110,  Y=01110222022201110, period Y---
       suffixes "", "-", "--0"
    Q: W=0010111202222021110, Z=011120222222021110, period Z--0--
       suffixes "", "-", "--0", "--0-"

It suffices to check Y---Y--0 and Z--0--Z. Nonadjacent blocks are out of range. Occupied separator sites in the Q construction are 23 places apart and interact only with neighbouring blocks. In P the possible final occupied site in the suffix is too far from the previous block to create any further condition. For the exception take

    W=00110222022201110,    V=022022201110--011102202220.

The repetition in P gives density 17/20. Conversely the length law implies L≤20h/3+O(1) on each finite interval, proving the matching density bound.

## Gap proof

For upper bounds start with m=17, restricting longer lag words to this prefix. Normalize W by order of colour appearance. For a fixed W write f_t for the longest track with at most t blanks. At a given test length L≥t it suffices to test exactly t blanks: a longer or less-erased track can be restricted to L positions and then erased further. Also f_{t+1}≥f_t+1 by appending a blank.

For an actual b-blank track, mark 0,L+1 and the blank positions. The n=b+1 successive gaps sum to L+1. Each block of t consecutive gaps has sum at most f_{t−1}+1, by considering the open interval between its two exterior marks. We prove the length formula as an upper bound for b instead of h; both profiles, including the one exception, increase strictly, so this suffices.

The verifier below checks f₁≤19 for all 2,010 normalized W, so f₀≤18. It classifies them as follows.

    A     1,592    f₂≤19
    B       373    f₂=20 and f₃≤25
    C         7    f₂=20 and f₃≥26
    D        32    f₂=21; all satisfy f₃≤22
    E         6    f₂≥22

For m=18 the verifier additionally checks directly that no length-22 track has two blanks, over all 1,176 normalized W, removing the one exceptional value at b=2.

### A, B and D

In A, triples, pairs and single gaps have sums at most 20,19,18 respectively. Partition into triples and a final remainder. This gives L≤P(b), even with one unit to spare when n is a multiple of three.

In D, the analogous bound for groups of four, with remainders of one, two or three gaps, is 23 with remainders 19,20,22. Hence L≤Q(b).

In B, single, double, triple and quadruple gap sums are bounded by 19,20,21,26. Let U(n) be the minimum cost for covering n gaps by consecutive groups at these prices; U(0)=0 and take the minimum over the final group. For n=1,...,12 this gives

    19,20,21,26,41,42,47,52,63,68,73,78.

Each is at most 1+max(P(n−1),Q(n−1)) and at most 1+P(n−1)+2. Adding twelve gaps costs at most 78 whereas P increases by 80. After at least one such extension the second comparison alone gives the required bound.

### C: no chain between surplus triples

Here f₁≤18 is also checked. Partition the gaps from the left into triples and at most one final singleton or pair. Each triple has sum at most 21. Compare its sum with 20; call 21 a surplus and 20 neutral. In the physical word these two types of open intervals are precisely legal tracks of lengths 20 and 19 with two blanks. A final singleton or pair has sum at most 18 or 19; call it full at equality. Its interval is then a full 17-letter word or a length-18 word with one blank respectively.

For each of the seven W, enumerate the surplus and neutral words. Starting from all surplus words, close under the following step: append a separating blank and a neutral word when this two-word concatenation is legal, and retain the new neutral word. The verifier checks that no reached word can be followed across one blank by a surplus word or a full final singleton or pair. This relaxation only tests adjacent pieces, which is sufficient for exclusion. The reached set sizes are 6,10,10,16,14,12,20.

It follows that successive surpluses must be separated by at least one deficit, so the total excess over 20 per triple is at most one. With no final remainder this gives the bound P(b). With a final singleton or pair the excess must be nonpositive if the remainder is full: total excess one would use up all deficits between consecutive surpluses, leaving only neutrals after the last surplus, contrary to the reachability test. If the remainder is not full it already loses at least one. Again L≤P(b).

### E: short boundary catalogues

For these six W the verifier checks f₁≤17 and f₂≤26. It proves two additional inequalities by short boundary tests.

* f₅≤38. In length 39 with five blanks the first and last 18 positions each require at least two blanks. One has exactly two; reverse to put it first. Enumerate these 18-letter prefixes and test whether the remaining 21 sites can contain exactly three blanks, retaining every lag restriction from the prefix. None works.
* f₈≤60. In length 61 with eight blanks the first and last 22 positions must now have exactly two blanks each: each needs at least two by f₁, and the complementary 39 positions need at least six by f₅. Enumerate both 22-letter boundary words and test the remaining 17 sites with four blanks and both boundaries fixed. The boundaries are mutually out of range. No join works.

Thus six consecutive gaps sum to at most 39, and nine sum to at most 61. For n=6a+s with 0≤s≤5, the remainder prices for s=0,1,2,4,5 are respectively 0,17,18,37,38. For the last two prices use f₅≤38 with appended blanks. Adding these prices to 39a gives at most 1+P(n−1) in each case. For s=3 and a≥1 take a nine-gap group and a−1 six-gap groups, costing at most 61+39(a−1)≤40a+21=1+P(n−1). Only n=3 remains, exactly the b=2 exception already treated.

## Stand-alone verifier

Run `node verify.js` with Node.js and no dependencies. The weak-word recursion tries each normalized letter permitted by the distinct-addend constraints. For a fixed W the track search records three masks of barred colours, including any fixed left and right neighbours. A site barred in all three colours must be blank. Otherwise every permitted colour and remaining blank option is tried. A true feasibility search can stop at the first solution; boundary and reachability catalogues use the complete enumeration mode. All bit-mask searches have length at most 27. The searches and argument here are independent of the separate 19-lag census.

Expected normalized counts are 2,010 and 1,176, and the five classes have sizes 1592,373,7,32,6. For class E the pairs of boundary catalogue sizes (length 18, length 22) are (42,34), (30,16), (42,34), (37,13), (13,5), (31,13).


Run `node verify-independent.js` for the same finite test specification with an independent domain-based feasibility solver, reverse tie-breaking and direct boundary handling. The separate fixed-blank-set audit independently reproduced all five lag-word classes, the seven path obstructions and the six boundary catalogues. See also [orders 14–16](../three-colour-erasures-14-16/README.md) and [the 19-lag period](../three-colour-erasures-19/README.md); the proof here does not depend on those catalogues.

**中文摘要：**17 阶和 18 阶三色距离码的最大跨度，是两种周期公式取大值，仅有 17 阶双空位的特例（26 格）。长期最优占用率是 17/20。此处没有改进五色弱 Schur 数的界。
