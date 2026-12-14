# The 19-lag law, its complete extremal counts, and the two- and three-erasure thresholds

Use [m]={1,...,m}. A weak three-word W on [m] forbids W_i=W_j=W_{i+j} for **distinct** positive i,j. A track V of length L over the same three letters and at most h blanks satisfies V_i=V_j=W_{j−i} for no occupied i<j at lag j−i≤m. Preserve indices at blanks. Write J₃⁽ʰ⁾(m) for the largest L over W and V. Count pairs only up to simultaneous renaming of letters, normalized by first occurrence in W. Reversal is not quotiented.

## A period-four length law and a one-time exception in its census

For every h=4k+r, 0≤r≤3,

    J₃⁽ʰ⁾(19) = 23k + j_r,     (j₀,j₁,j₂,j₃) = (18,19,21,22).

The exact counts of normalized extremal pairs are

                            r=0       r=1       r=2       r=3
    k=0                     187      2900       408      5174
    k=1                       1        10         2        52
    every k≥2                 1        10         2        16.

For k≥1 all such pairs use W*=0010111202222021110, except for 36 pairs at h=7 using W'=0010111202222222011. These 36 exceptional transitions cannot be continued to a second transition. The sharp occupied density on infinite tracks is 19/23.

### Proof of lengths

The short direct verifier below excludes the following (m,L,h), even allowing fewer than h blanks:

    (17,27,2), (18,22,2), (19,23,3), (19,20,1).

For exclusion at the stated length it suffices to test exactly h blanks, since further erasures preserve validity. Any longer track can first be restricted to the stated length. A result at m applies as an upper bound to all longer lag words by restriction of W. In particular at m=19 the one-, two- and three-blank maxima are at most 19,21,22. A full track has length at most 18 by appending a blank.

Use the actual number b of blanks and mark the two exterior positions 0,L+1. In the resulting b+1 gaps, every t consecutive gaps sum to at most 1+j_{t−1} for 1≤t≤4. Indeed the open interval they span contains t−1 blanks. If b=4k+r, group the gaps into k quadruples and a final group of r+1. This gives the claimed bound. The formula is strictly increasing in b, so it holds also with an erasure budget. Equality requires using the full budget.

For equality let Y=011120222222021110 and take the infinite repetition of the 23-letter word

    Y--0--

against W*. Consecutive full Y blocks and their interposed separator pass the direct lag check. Only neighbouring Y blocks can interact. Two occupied separator letters are 23 positions apart, and each can interact only with the neighbouring Y blocks. A prefix formed from k full periods followed by Y and then respectively the empty string, "-", "--0", or "--0-" attains the formula. The infinite word has density 19/23. Applying the bound on arbitrary finite intervals, L≤23b/4+18, proves the matching upper density.

### Proof of the census

Let u₀=0, u₁,...,u_h be the blank positions and u_{h+1}=L+1. Write s=r+1. In an extremal word, for i=0,...,k partition the gaps into i quadruples, one group of s gaps and k−i quadruples. Every group must attain its own upper bound. Hence

    u_{4i}=23i,       u_{4i+s}=23i+j_r+1.

The interval between these marks is a word A_i of length j_r with exactly r blanks. Between successive A_i and A_{i+1} is a string C_i of length 23−j_r whose first and last characters are blank, containing exactly 4−r blanks. At r=3 this is a single blank. This decomposition is unique.

For each fixed W the vertices of a directed graph are all legal A of length j_r with r blanks. For every permitted string C put an edge A→B labelled C exactly when A C B passes all lag tests. Distinct labels give distinct edges. The extremal pairs at fixed W are in bijection with walks of length k, including isolated vertices when k=0. Necessity follows by taking the indicated subintervals. For sufficiency every omitted cross-check is at distance greater than 19: consecutive centre strings are separated by at least 18 sites and both boundary positions of each centre are blank, and a block and a nonadjacent centre are at distance at least 24. A block and a nonadjacent block are farther still.

The exhaustive verifier gives the following nonempty edge graphs. A common vertex has both positive indegree and positive outdegree.

    r  W     edges   common vertices   sum of indegree times outdegree
    0  W*       1          1                          1
    1  W*      10          2                         10
    2  W*       2          2                          2
    3  W*      16          4                         16
    3  W'      36          0                          0

In each case the subgraph on the common vertices consists of exactly one loop on each vertex and no other edges. For k≥2 all internal vertices of a walk are common, hence identical, with all intermediate loops forced. Its first and last edges can be chosen independently. Thus the final column gives every walk count from k=2 onwards, with no extrapolation from finite samples. The counts at k=0 come from the complete short-word catalogues.

## The shorter-budget thresholds for all lag lengths

Combining the four exclusions above and the witnesses below with the earlier [9–13](../three-colour-arbitrary-erasures/README.md) and [14–16](../three-colour-erasures-14-16/README.md) lag laws gives:

    m                 1–8     9–13    14–16    17    18    19–23    ≥24
    two blanks          ∞       41       34    26    21       21    no W
    three blanks        ∞       55       37    37    37       22    no W

The 19-lag law and all its counts above are independent of the earlier results. For the combined table the upper bound 37 with three blanks at 17,18 follows by prefix restriction to lag 14, already proved in the 14–16 law. Direct witnesses for the new entries, truncating W if necessary, are

    m=17, h=2     W=00110222022201110         V=022022201110--011102202220
    m=18, h=3     W=001110220222201110        V=01110222022201110---01110222022201110
    m=23, h=2     W=00101110220222202212101   V=0111-02222022220-1110

The last witness followed by one blank gives length 22 with three blanks.

These are distance-code statements, not new numerical bounds on WS(5).

## Self-contained 19-lag verification

Run `node verify.js` in ordinary Node.js, with no imports or external tables. The scan enumerates normalized weak words by first appearance. For each track, the three masks record which positions forbid that letter, updated for every matching lag when a site is coloured. A position with all three letters barred is forced blank. Otherwise all permitted colours and the blank option, when available, are explored. The deterministic choice of the next site and the forced-blank loop count each word once. No track here exceeds 27 positions in the bit-mask scan. To test all joins, a valid left block followed by its centre bars letters at positions in the right block. The right block is already known to be legal; all surviving concatenations are additionally checked directly. The expected short-catalogue totals and graph checks are included. The four exclusion search counts (normalized W, search calls) are (2010,1124767), (1176,679132), (710,1331367), (710,102757). The numbers of candidate joins at r=0,1,2,3 are 4653, 387120, 2568, 333564.


Run `node verify-independent.js` for an independently written rightmost-tie constraint search followed by literal full-join validation. It reproduces the four exclusions, 727,905 possible oriented joins, and all edge/path counts. The separate independent audit also tested fixed blank sets rather than using the track search's blank decisions. The graph of common vertices is used to prove the formula for every length, not to infer it from initial numerical samples.

**中文摘要：**19 阶三色距离码每多允许四个空位，最大跨度增加 23 格；极限占用密度恰为 19/23。所有最优方案的个数都能算出，并证明恰有 36 个只在 7 个空位时出现、不能继续拼接的例外。五色弱 Schur 数的数值界不变。

Keywords: weak Schur distance code, 19 lags, arbitrary erasures, period four, exact extremal counts, labelled seam graph, sharp density 19/23.
