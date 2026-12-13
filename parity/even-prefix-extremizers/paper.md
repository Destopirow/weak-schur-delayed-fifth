---
title: "Distance codes and the complete count of delayed-even extremizers at 190"
date: "2026-12-13"
keywords: weak Schur number, delayed fifth colour, parity, distance codes, exact extremizer count, graph independent sets
---

Write $W_i=\chi(2i)$ and $O_j=\chi(2j-1)$. In a weak colouring we forbid same-colour $x,y,x+y$ only for $x\ne y$. For the [190-site maximum under a four-colour condition on the first 66 evens](../delayed-fifth-even/README.md), we prove that the extremal family has exactly **6,422,865,142,023,360** orbits up to colour permutation. The result is a count for the 66-even condition, not for the weaker 65-even condition.

## Distance-code invariant

For $t=WS(k)$ and a normalized weak $k$-colour word $W$ of length $t$, call $V$ a compatible code if $V_a=V_b=c$ and $b-a\le t$ imply $W_{b-a}\ne c$. The catalogue of shorter weak Schur numbers starts with $WS(1),\ldots,WS(4)=2,8,23,66$ (see [Blanchard, Harary and Reis](https://www.emis.de/ft/19362)). We get the following exhaustive counts; words are ordered and reversal is not quotiented out.

| Colours | Maximum length of $V$ | Prefixes with a maximum code | Distinct maximum codes | Compatible maximum pairs |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 |
| 2 | 4 | 1 | 3 | 3 |
| 3 | 17 | 3 | 40 | 100 |
| 4 | 60 | 19,704 | 4,584 | 32,714,496 |

The cases through three are finite direct enumerations. For four labels, use the previously verified 29,931-word catalogue and first keep only restrictions from lags having the same label in every prefix. This relaxed code CSP has no length-61 word, and 9,084 length-60 words. Then test every remaining necessary lag condition against each actual prefix using finite bitsets. Every compatible pair is thereby counted.

An off-grid arithmetic progression with difference $d$ of length exceeding the table's maximum cannot use only the same $k$ colours as the anchor word on $d,2d,\ldots,td$. If two progression terms have equal colour at a relevant lag, their difference is a distinct addend on that grid. The bound is achievable for $d=2$ in the corresponding parity-restricted problem. Write $r=\lfloor(t+2)/2\rfloor$ and $m$ for the table maximum, label the first $t$ evens by a compatible prefix and the final $m$ odds by its code, and use one new label for all remaining evens and the first $r$ odds. There are no new-label weak sums: the early-odd sums have even half-index at most $2r-2\le t$, and the sums of new-label evens exceed the interval. Late-odd sums have even half-index greater than $t$; differences of two late odds are protected by the code. The lengths are 6, 18, 58 and 188.

## Fixed core of a 190-site colouring

Normalize labels 0 through 3 by first occurrence in $W_1,\ldots,W_{66}$; the fifth label is 4. The next even label $W_{67}$ must be 4 since $WS(4)=66$. To the ordinary weak clauses, even-appearance order and the permissible masks from the 66-catalogue, append the disjunction
$$O_{34}\ne4\ \lor\ O_{35}\ne4\ \lor\ W_{68}=4\ \lor\ \bigvee_{j=36}^{95}(O_j=4).$$
The supplied checked RUP refutation of this formula forces $O_{34}=O_{35}=4$ and old labels at $W_{68}$ and $O_{36},\ldots,O_{95}$. Also $O_{33}\ne4$ by $O_{33}+O_{35}$ at the position of $W_{67}$: explicitly, $65+69=134$. The late odd block $V=(O_{36},\ldots,O_{95})$ is a maximum distance code against the even prefix.

Write $a=O_{33}$ and $b=W_{68}$. The remaining fixed-core tests are:

1. No two old even indices $i,68-i$ with $2\le i\le33$ share label $b$.
2. No pair $V_s,W_{s+2}$ shares label $a$, since $s+2$ is its difference from odd position 33 in the odd subsequence.
3. The labels $a,b,V_1$ are not all equal, since $O_{33}$ and $O_{36}$ sum at even index 68.

The exhaustive pair checker leaves 573,008 fixed cores, all with $a=b=0$, using 1,531 even prefixes and 1,112 late odd words. These conditions are sufficient for extending the core by assigning label 4 to the remaining 59 sites $O_1,\ldots,O_{32}$ and $W_{69},\ldots,W_{95}$. Indeed, the fixed 4-odds at indices 34 and 35 sum at $W_{68}$, which is old; all lesser sums of distinct 4-odds lie in $W_1,\ldots,W_{66}$. No relevant 4-odd difference reaches an even index carrying 4. Two old late odds sum at even index at least 72, and $O_{33}$ with the late odds can meet a fixed old even index only at 68. Old even-only restrictions are the weak prefix and item 1; old odd differences are precisely the compatibility and item 2. Both late even summands labelled 4 would give an out-of-range sum.

## Independent sets count the full fibre

Take the 59 optional sites one at a time. An assignment of an old label to a site is an available graph vertex exactly when it makes no forbidden triple with two fixed sites carrying that old label. Two available vertices are adjacent if they prescribe different labels to the same site, or their same old label with one fixed site yields a forbidden triple. None of the 59 optional sites can supply all three terms of a weak triple by themselves: the early odd sums have even index at most 62, the late even sums are out of range, and mixing a late even and early odd cannot sum to an optional early odd. Thus a completion is exactly an independent set, putting label 4 at all unselected sites. That default is safe because the all-4 reset was already valid.

The [independent implementation](count_independent.cc) generates arithmetic triples on actual positions and derives all unary constraints and graph edges. It verifies the compact vertex and edge metadata against all fixed cores, rather than assuming the metadata complete. Across these cores there are 64 possible old choices, with fewer than 64 active in each. There are 102,524 distinct graphs with their multiplicities. The count for an active vertex is the sum of the counts after excluding it and after taking it and excluding its closed neighbourhood. Counts multiply by connected component, and an isolated vertex contributes a factor two; the code checks the entire cache key. Sum the independent-set counts weighted by fixed-core multiplicity. This gives 6,422,865,142,023,360. Every word uses all five colours, so the labelled count is 120 times this, or 770,743,817,042,803,200.

The [replay](README.md) verifies the positional proof, enumerates the code and core catalogues and recounts all completions. This is a classification of extremizers under a specified even-prefix restriction; it is not a claim about the unrestricted $WS(5)$.
