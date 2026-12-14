# Five exact erasure rows for the final four three-colour lag lengths

Let W be a weak three-word on [m]: forbid W_i=W_j=W_{i+j} only for distinct positive addends i,j. A track V has L indexed positions with at most h blanks. At occupied i<j with j−i≤m, disallow V_i=V_j=W_{j−i}. Blanks do not compress the indexing. Let J₃⁽ʰ⁾(m) be the greatest span L over choices of W and V on the same three-letter palette.

The following entries are exact:

    blanks h        m=20    m=21    m=22    m=23
       4              29      28      23      23
       5              41      40      28      25
       6              43      43      40      28
       7              45      44      41      31
       8              47      46      44      43

The jumps move between lag lengths. At m=20, one additional erasure after four increases the optimum span by twelve sites. At m=22 this jump occurs after five, and at m=23 after seven. The table does not extrapolate to any larger erasure budget or assert a numerical bound on WS(5).

## Stand-alone proof and verifier

The lower-bound witnesses are listed directly at the beginning of the verifier and tested against every lag and every distinct-addend relation. A witness also works after restricting its W to a shorter prefix. An upper bound for one lag length holds for every larger lag length. Equal consecutive entries are therefore checked for infeasibility at just the smallest relevant m.

For the upper bound at a proposed optimum j, test L=j+1 with at most h blanks. Any longer word could be restricted to length L. First establish the uniform three-erasure upper bound 22 directly at m=20. For each subsequent row, write p for the previous row's upper bound at the current m. Every blank in a counterexample has one-based position in [L−p,p+1]: the intervals strictly to its left and right have at most h−1 blanks, each hence has length at most p. This rule restricts the positions where a blank may be assigned and imposes no extra condition on occupied sites.

For L≤32 search the entire track. For L>32 split after floor(L/2) sites. By reversal we may require at most floor(h/2) blanks among the first floor(L/2) sites: these sites and the last floor(L/2) sites are disjoint. Search the left part first, reserving ceil(h/2) units of the total budget so they cannot be spent on the left. While colouring the left, record all forbidden right-hand colours across the cut. Search the right with the complete remaining budget, which may exceed this reserve. In particular the longer right half in an odd-length test contains the middle site.

For a fixed W, masks record all sites where a particular colour is barred by a previously selected position at the corresponding lag. If all colours are barred, a blank is forced and must be permitted by the blank interval and the remaining budget. At every other branch all unbarred colours and the legal blank option are tried. Weak lag words are normalized by first occurrence of each colour. There are respectively 357,151,32,3 at lengths 20 through 23. No external word catalogue, SAT solver or predecessor certificate is used.

## Original density brackets and the later exact result

For the exact occupied densities and sharp affine bounds for any number of blanks, see the [all-length certificate](sharp-affine.md). The finite table alone yields the following brackets.

Let ρ(m) denote the supremum over W and corresponding infinite tracks of upper asymptotic occupied density. The following bounds are immediate:

    m=20      18/23 ≤ ρ ≤ 13/16
    m=21      18/23 ≤ ρ ≤ 38/47
    m=22      19/26 ≤ ρ ≤ 19/24
    m=23      19/27 ≤ ρ ≤ 3/4.

Indeed each window of length J₃⁽ʰ⁾(m)+1 requires at least h+1 blanks. Use h=8,8,4,7 respectively and disjoint windows. For the lower bounds the verifier checks the three displayed periodic constructions in its cycles list, with the first serving both m=20 and m=21. Testing two periods suffices since the period exceeds the lag length.

## Replay

Run `node verify.js` with Node.js, no dependencies. The expected recursive visit counts by h=3,...,8 and m=20,...,23 are as follows. A zero means the restriction argument was used.

    617539       0       0       0
    395002  134421   77440       0
     47970  108518   86802    9594
    399253       0  264950   34867
    339236  284341  424500  113793
   1633271  964936 1256295   35240


The separate audit treated each track as one 64-bit constraint system, without splitting in half or using reflection. It repeated all 20 upper bounds plus the bootstrap at m=20 and three blanks, including both entries inherited by monotonicity here. All 3,072 (lag word, test) cases were negative. The literal witnesses cover all 20 entries by prefix restriction. The original replay yields density bounds only; the separate [all-length certificate](sharp-affine.md) now gives exact rates.

中文：20–23 阶三色差距码在允许 4–8 个空位时，20 个最大跨度均已核定。无穷密度已由[独立后续证明](sharp-affine.md)确定；不改变五色弱 Schur 数数值界。

Keywords: weak Schur distance codes, 20–23 lags, exact bounded erasure profile, 4–8 blanks, finite constraint search, density bounds.
