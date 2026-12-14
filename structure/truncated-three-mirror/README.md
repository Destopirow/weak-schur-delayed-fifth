# Truncated three-colour lag codes, mirror rigidity and the diagonal-block cliff

This is a finite structural result for weak Schur colourings. It does not determine WS(5), change its proven interval, or assert a four-label mirror theorem. The previously known untruncated two-row value alone is not a novelty claim.

Let [n]={1,...,n}. A weak k-word labels [n] by at most k names with no x<y, x+y≤n having all three labels equal. Words are normalized by first appearance; an orbit means only that global label renamings have been identified. Write F_4(a)=max{N≥2a: a weak four-word on [N] is constant on [a,2a]}, undefined for an empty set. The parameter m is the length of the lag word W, and v denotes the row length |V|. V is not itself required to be weak.

For k=3, let J_k(m) be the largest length of V over three labels for which a weak three-colouring W of [m] exists, and no V_i=V_j=W_{j−i} occurs for i<j, j−i≤m. No condition at larger lags. The result is

    1..8: infinite
    9: 21
    10..21: 18
    22..23: 17
    m≥24: no W

For m≤8 take W to be a prefix of 00101110 and repeat 2 in V. The remaining exact normalized pair census follows. Normalization is first appearance in W, which uses all three names. Rows give m, number of normalized weak W, optimum, number of pairs at optimum, number of W among those, number of distinct V.

    9    525 21   2  1  2
    10   920 18   8  3  5
    11  1438 18  10  4  4
    12  2009 18  13  5  4
    13  2603 18  13  5  4
    14  2856 18  23  9  4
    15  2929 18  36 14  4
    16  2452 18  85 33  4
    17  2010 18  92 40  4
    18  1176 18 169 71  4
    19   710 18 187 77  4
    20   357 18  74 36  4
    21   151 18   8  8  1
    22    32 17 650 23 45
    23     3 17 100  3 40

Extremal mirror rigidity. For 10≤m≤21, every V of length 18 has either (2,3,3) or (2,3,4) equal monochromatic mirrored pairs grouped by label, i.e. index sums 19. The only five possible V are

    011102220222201110
    011102222022201110
    011102222222201110
    011120222222021110
    101212022220212101

The last possibility requires m=10. For every such V the initial eight W symbols are 00101112 or 00111102. Thus in any larger lag instance whose first ten lag sites use three labels, every 18-window of track restricted to those same labels must be one of these five. Here an 18-window means 18 **consecutive original track positions**, all carrying labels in the same triple; one may not delete the other labels and compress the track. This applies to non-self-opposite signed tracks when each relevant lag is the sum or difference of distinct positive integers. The $m=10$ test suffices.

Diagonal blocks. For a≥11 and a≤24, the exact greatest N for which a weak four-colouring of [N] has [a,2a] monochromatic is

    11≤a≤22:   2a+18
    23≤a≤24:   2a+17.

Indeed, the first m=a−1 positions are old by differences, and all 2a−1 sites 2a+1,...,4a−1 when present are old by distinct block sums. Hence J_3(m) gives the upper bound. Conversely insert a+1 copies of a new fourth name between W and V. No old pair except prefix sums and prefix/row lags can violate weakness since low-low sums fall below V and V-V sums exceed N. This is a bijection; the number of normalized extremizers is exactly the pair column in the table for m=a−1. At a≥25 no solution exists since W would need 24 sites.

At a=10 it would be incorrect to use 2a+21 as an upper bound: 2a−1=19 is smaller than 21 and site 40 could be the new colour again. At N≥39 the initial W9 and V19 must be one of exactly seven normalized pairs. Explicitly, positions 1..9 have only the three old labels, since each i<10 occurs as a difference (10+i)−10 with both endpoints in the block and i≠10. All three old labels occur since WS(2)=8. Sites 10..20 are the new label 3. Each site 21..39 is a sum of distinct sites of [10,20], hence is old. These 19 sites in order form V. Their equal-colour pairs at distance d≤9 forbid W_d in that colour. There are no other constraints: a low-low sum is <21, a tail-tail sum exceeds 39, and any triple containing both the block name and an old name is harmless. Consequently the seven complete normalized 39-site entry words are exactly

    001011102333333333330210121222022212101
    001011102333333333330211102222022220111
    001011102333333333331012120222220212101
    001011102333333333331012122202221210120
    001011102333333333331110222202222011120
    001011102333333333332101212220222121012
    001011102333333333332111022220222201112

For a current full word Z of length t, the next letter may be any k in {0,1,2,3} except a colour shared by some Z_i and Z_{t+1-i}, where 1≤i<t+1-i. Keeping the strict inequality is essential, particularly when appending site 40. Appending every possible legal letter to these seven words, to exhaustion, gives 43,316 nodes, maximum N=56 and exactly 48 colour orbits there. Witness:

    00101110233333333333021110222202222011120333202233312101

This gives a drop of 16 from 56 at a=10 to 40 at a=11. The absolute horizon restriction is structurally relevant even if not a global bound.

## Optional small starts from the public grouped catalogues

The exact values for $a=1,2,3,8,9$ are respectively 66, 62, 63, 63, 65,
with 29,931, 24, 78, 32, and 10,057 colour orbits. This part uses the
prior complete public catalogues rather than the standalone lag
enumeration. Each contributing support group at $a=2,3,8,9$ is uniformly
fixed to one common colour on the interval. At the next length, no
support group can have the requested monochromatic block. For $4\le a\le7$
the same test rules out length 62, proving only $F_4(a)\le61$.

Use the pinned catalogues [group62](https://github.com/Destopirow/weak-schur-delayed-fifth/blob/440768cb280cb4aba209155c297cfe7c1e2025b6/out/group62),
[group63](https://github.com/Destopirow/weak-schur-delayed-fifth/blob/440768cb280cb4aba209155c297cfe7c1e2025b6/out/group63), [group64](https://github.com/Destopirow/weak-schur-delayed-fifth/blob/440768cb280cb4aba209155c297cfe7c1e2025b6/out/group64),
[groups65.txt](https://github.com/Destopirow/weak-schur-delayed-fifth/blob/440768cb280cb4aba209155c297cfe7c1e2025b6/parity/delayed-fifth-even/data/groups65.txt), and
[even-66-catalogue.txt.gz](https://github.com/Destopirow/weak-schur-delayed-fifth/blob/440768cb280cb4aba209155c297cfe7c1e2025b6/parity/two-odd-colours/even-66-catalogue.txt.gz).
After saving them under those names, run `python3 -B verify-groups.py`.
The script checks the digests, the optional counts, and the following
projection: the ten length-64 support groups admitting the prefix
`00101110` force `0010111022` in the first ten positions. Thus where the
three-colour restriction applies, none of these groups can have an
18-window of consecutive original track sites using only those three
labels. This is not a four-label mirror theorem.

## Reproduction

For J3: Enumerate W left to right using each previous colour or a single new representative. Given W, the explicit lag graph bans at each assignment all equal-colour partners at forbidden lags. Reject a site with empty domain; choose a singleton if present, otherwise a minimum-domain site, and use every remaining colour. No budget. Upper tests v+1 need only be done at m=9,10,22 because W truncation preserves compatibility. All V and all block extremizers are additionally rechecked by direct loops. The a=10 search is a separate forward append DFS.

Run `python3 -B verify-j3.py` or `node verify-j3-independent.js` from this directory. Both are standalone and require no solver or dataset. Independent C++, JavaScript and Python enumerations agree. The JavaScript replay uses a literal lag graph and minimum-domain variables, separately enumerating the $a=10$ extensions.

For the underlying definitions and the known $WS(2)=8$ and $WS(3)=23$, see the weak-Schur discussion in [Heule, Schur Number Five](https://cdn.aaai.org/ojs/12209/12209-13-15737-1-2-20201228.pdf#page=2). For structured five-colour constructions, see [Vicenzi et al.](https://arxiv.org/abs/2611.22032). The new counts here concern truncated lag codes and monochromatic diagonal blocks, not the unrestricted $WS(5)$ problem.

中文：三色滞后码放宽到只限制前 $m$ 个距离，精确最大长度在 $m=9$ 为 21，$10\le m\le21$ 为 18，$22\le m\le23$ 为 17。四色弱染色中，要求 $[10,20]$ 同色时可达到 56；改成要求 $[11,22]$ 同色时只能到 40。

Keywords: weak Schur numbers, truncated distance code, lag graph, mirror rigidity, monochromatic interval, diagonal block, orbit count, exact enumeration.
