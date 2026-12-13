---
title: "One odd block per colour in weak Schur partitions"
date: "2026-12-13"
keywords: weak Schur numbers, weakly sum-free partitions, parity, odd subsequence, contiguous colour classes
---

Let $R(k)$ be the largest $N$ for which $[1,N]$ admits a weak $k$-colouring in which each colour occupies at most one block of consecutive entries in the subsequence $1,3,5,\ldots$. Weakness means that $x+y=z$ is forbidden only if $x\ne y$ and the three sites have the same colour. Even sites have no block restriction.

**Theorem.** $R(3)=19$, $R(4)=50$, and $R(5)=142$. At length 142 there are 1,706,784 admissible five-colourings up to a permutation of labels.

## Three and four colours

Order the colours by first appearance on odd sites, with colours never used there last. The first odd label is 0, and the label of each subsequent odd position either stays or increases by one. This condition captures the block property exactly, and is implemented by two implications for an adjacent pair and each candidate label. Combine these with the usual one-colour and distinct-addend clauses. The supplied RUP checks exclude length 20 for three labels and length 51 for four. The block restriction is inherited by prefixes. Explicit witnesses at 19 and 50 complete these two claims.

## Five colours: the late-block obstruction

Work at length 142 and let $W_i$ be the colour of $2i$, for $1\le i\le71$. The even subword uses all five colours by $WS(4)=66$. Order the colour names by their first appearance on even sites. If $p_c$ denotes the first even index in colour $c$, the [small weak Schur numbers](https://www.emis.de/ft/19362) give
$$
(p_0,p_1,p_2,p_3,p_4)\ \le\ (1,3,9,24,67)
$$
componentwise. The odd block of colour $c$ has length at most $p_c$: otherwise two of its odd indices differ by $p_c$, making a forbidden sum with $2p_c$. The first four colours therefore occupy at most 37 odd positions in all. The block of colour 4, say odd indices $j,\ldots,r$, has length at least 34 and in particular $p_4\ge34$.

The sums of two distinct odd sites in this block have halved indices $2j,\ldots,2r-2$. Therefore either $p_4>2r-2$ (early block) or $p_4<2j$ (late block). In the late case $j\ge18$. Also $j\le26$: otherwise the first 52 sites would avoid colour 4, contradicting $R(4)=50$. The colour-4 block has length at least 34 and contains every odd index from 26 to 51. Its sums exclude colour 4 at every even index 52 through 71.

The late-case RUP proof checks exactly these necessary facts. In addition to ordinary weak-sum clauses, order even first appearances and constrain $p_c$ as above. A Boolean states whether each label has already occurred by a given odd index; if it has occurred before and appears now, the immediately preceding odd position must also have that label. Add the gap bounds $1,3,9,24,67$ as redundant clauses justified by the block-length argument. Add absence of colour 4 on the first 33 evens and first 17 odds, its presence between odd indices 18 and 26 and at every odd index 26 through 51, and its absence on even indices 52 through 71. The checked contradiction rules out the late case.

## Early shape and exact count

In the early case $2r-2<p_4\le67$, so $r\le34$. Since the block has length at least 34, it occupies precisely the first 34 odd positions, and $p_4=67$. The four remaining odd blocks have lengths $1,3,9,24$ for colours 0 through 3, in any order. Their lengths must attain their individual upper bounds because they fill exactly 37 sites. Thus all $p_c$ attain the displayed bounds. An extension to length 143 would have to continue the final block, already at its limit, or return to a colour with a completed block. Neither is possible.

The initial 66 even labels form one of the previously verified 29,931 weak four-colour words in order of first appearance. Appending five positions to these seeds gives the following complete suffix census:

| Last five even colours | Words |
|---|---:|
| 44444 | 29,931 |
| 44044 | 19,944 |
| 44404 | 11,247 |
| 44440 | 5,116 |
| 40444 | 4,878 |
| **Total** | **71,116** |

All 24 orders of the last four odd blocks occur with each even word. Within an odd block, differences cannot reach its first even occurrence. Within the leading 4 block, sums reach at most halved index 66. For any of the four later blocks, sums are at halved index at least 70. At even indices 70 and 71 the displayed suffix list permits no conflict except potentially colour 0, which is a singleton among the odd blocks and has no sum of distinct sites. This proves both that the family is exhaustive and that every counted word is valid. The orbit count is $71{,}116\cdot24=1{,}706{,}784$. Since all five colours occur, multiply by $5!$ for labelled words.

The [verification package](README.md) regenerates all three formulas, checks the RUP proofs, checks the witnesses, and recomputes the exact suffix census. This concerns an additional block condition on odd positions and does not change the unrestricted five-colour weak Schur bounds studied, for example, by [Vicenzi et al.](https://arxiv.org/abs/2611.22032).
