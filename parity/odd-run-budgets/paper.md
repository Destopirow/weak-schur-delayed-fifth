---
title: "The first six odd-run thresholds for weak five-colourings"
date: "2026-12-13"
keywords: weak Schur numbers, parity, bounded runs, six odd runs, 164, exact classification
---

Let $I_r$ be the greatest length of an interval weakly coloured with five labels and at most $r$ maximal constant-colour runs on its odd subsequence. The same label may occur in several runs. Weakly coloured means no monochromatic $x,y,x+y$ with $x\ne y$. Then
$$ (I_1,I_2,I_3,I_4,I_5,I_6)=(133,133,134,152,158,164).$$
The exact counts in the [summary](README.md) are up to permutation of all five labels.

## Endpoints at 133

At length 134, all five colours appear on the 67 even sites, by $WS(4)=66$. The direct exhaustive candidate test below finds only two possible odd words, each with three runs, so $I_1,I_2\le133$. To attain length 133 with one run, put all odds in the colour absent from the evens; those 66 even sites are a normalized weak four-word after halving. The resulting count is 29,931.

For two odd runs at 133, split the 67 odd sites into lengths $i$ and $67-i$ with colours $A,B$. In halved even coordinates, colour $A$ is forbidden on indices 1 through $2i-2$ within the domain and $B$ is forbidden on 1 through $66-i$ and $2i+2$ through 66. If $i\ge34$ then $A$ is absent from the evens; if $i\le21$ then $B$ is absent. Otherwise both are absent from at least the first 33 even sites, impossible because $WS(3)=23$. Only one label may be absent from the even sites. Normalize the four even labels by first appearance, and give the missing label 4. In every catalogue word the even first appearances are at 1, 3, 9 and 24, verified directly from the catalogue. If the shared label $c$ ends the odd word, its block has length at most $p_c$, its first even index: its within-block sums are then all beyond even index 66. If it starts the odd word its length is at most $\lfloor(p_c+1)/2\rfloor$, because all even indices below $2i-1$ are forbidden. Both restrictions are sufficient. Including the one-run word, this gives 58 odd arrangements per even word and the count 1,735,998.

## Endpoints above 133

For $N\ge134$, every colour appears on the evens. Normalize by that appearance order. The first occurrence of colour $c$ among the even half-indices is at most respectively 1, 3, 9, 24, or 67. A run in the odd subsequence cannot be longer than that first index. Two equal-coloured odd indices $i<j$ prohibit their label at the even half-indices $j-i$ and $i+j-1$. These are all cross-parity constraints.

At $N=134,135,152,153,164,165$ the verification independently adds odd indices one position at a time, bounding the number and permissible lengths of runs, and tests candidate even palettes. The first permitted index for each successive even label must be at most its first-occurrence bound, and all earlier positions must permit at least one earlier label. This is a necessary condition: every actual normalized first occurrence is at least the corresponding greedily chosen index, by induction. It is safe while building a partial odd prefix because adding more odd constraints only removes permissions. At 134 the only viable odd words are $4^{34}$ followed by $2^9$ and $3^{24}$ in either order. Both extend using any normalized 66-site four-colour even word followed by colour 4. At 135 no odd words remain.

At 152 and 153 there are 142 and 109 candidates after this cheap filter. The accompanying selector proofs refute all but one at 152, where the odd word is $4^{34},2^9,3^{24},2^9$; and refute every one at 153. The [five-run proof](../five-odd-runs/README.md) treats 158 and 159 separately.

For 164 and 165 it suffices to treat exactly six runs, since at most five is impossible at 159 and remains impossible above it by prefix restriction. From the verified 159 selector refutation, the first 79 entries of any even word in numerical first-appearance order cannot contain any of the 205 contradictory masks. Using this consequence of the **even-only selector CNF** does not assume the 164/165 colourings have at most five odd runs. Its normalization remains valid on the first 79 even entries, because all first appearances occur by index 67. This removes incompatible six-run candidates, leaving 80,015 at 164 and 66,462 at 165. The additional selector formulas, with 723 and 589 mask subsets respectively, are fully RUP refuted. The coverage verifier checks that each candidate either contains a certified subset or is explicitly listed among the viable templates with a verified witness. The 165 list is empty. Prefix restriction is hereditary, so the four excluded lengths also exclude all larger lengths in their respective regimes.

## Six-run extremizers and counts

At 164 the odd word starts with $4^{34}$. After it, place the three blocks $2^9,3^{24},2^9$ in that order; pick two distinct gaps (including before and after) and insert a block $1^3$ into each. The six templates are all possible and exhaustive. Number the gaps 0, 1, 2, 3 from left to right:

| Chosen gaps | Compatible even words |
|---|---:|
| 0 and 1 | 9,516,598 |
| 0 and 2 | 1,780,644 |
| 0 and 3 | 15,080,234 |
| 1 and 2 | 15,080,234 |
| 1 and 3 | 1,780,644 |
| 2 and 3 | 15,080,234 |

The six even families have union size 15,080,234 and intersection size 1,122,764. Unlike the 158-site case they are not all identical. Their summed count is 58,318,588 orbits, or 6,998,230,560 labelled words.

For all endpoints above 133 the leading block $4^{34}$ forbids colour 4 throughout the first 66 even half-indices by its sums and differences. The independently checked counter extends each of the 29,931 normalized four-colour seeds. It tracks viable odd templates alongside the ordinary weak even constraints: choosing a tail colour removes all incompatible templates. Pair sums within the seed contribute initial weak restrictions, and once a new tail colour is assigned only its sums with low seed sites can constrain a later index. Thus the code counts each even word once for the union and once within every compatible template. All five labels occur at every counted endpoint, so a normalized word gives $5!$ labelled words.

The smaller weak Schur constants used here are from [Blanchard, Harary and Reis](https://www.emis.de/ft/19362). The proof is about a prescribed odd run budget, unlike the ordinary interval construction problem in [Vicenzi et al.](https://arxiv.org/abs/2611.22032). It does not decide any new unrestricted weak Schur bound.
