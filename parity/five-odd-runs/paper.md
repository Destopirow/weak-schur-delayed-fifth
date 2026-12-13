---
title: "At most five odd runs: an exact threshold for weak five-colourings"
date: "2026-12-13"
keywords: weak Schur numbers, weakly sum-free, parity, bounded runs, exact enumeration, 158
---

Call a maximal constant block in the odd subsequence $1,3,5,\ldots$ a run. Runs need not use distinct colours. A weak colouring forbids monochromatic $x,y,x+y$ for $x\ne y$.

**Theorem.** A weak five-coloured interval with at most five odd runs has length at most 158, and this bound is attained. In the order of first appearance on the evens, label the colours 0 through 4. All extremal odd words consist of $4^{34}$ followed by $2^9,3^{24},2^9$, with $1^3$ inserted in one of the four gaps of this latter sequence, including before or after it. The same 3,129,006 even words are compatible with each of these four odd templates.

This is distinct from [one block per odd colour](../single-odd-block/README.md), a stricter condition which does not let colour 2 return. Here no restrictions are imposed on the runs of the even subsequence.

## 1. Complete projection on the evens

At lengths 158 and 159 there are 79 even sites. Write $W_i$ for the colour of $2i$, and $O_j$ for that of $2j-1$. The even subsequence is itself weakly coloured. Order the colours by their first even appearance $p_c$; all five appear since $WS(4)=66$. From the four smaller weak Schur numbers [of Blanchard, Harary and Reis](https://www.emis.de/ft/19362), first appearances satisfy
$$p_0,p_1,p_2,p_3,p_4\le 1,3,9,24,67$$
respectively. A run of colour $c$ has length at most $p_c$, since a longer run contains two odd sites whose difference is $2p_c$. Consequently a single run cannot cover the odd subsequence at either length.

When $O_i=O_j=c$ for $i<j$, forbid $c$ at half-even indices $j-i$ and $i+j-1$, when available. This captures respectively a difference and a sum of two distinct odd sites. All remaining constraints are entirely even. In particular, once the odd word is fixed, its palette masks on the evens describe exactly the cross-parity constraints.

The exhaustive [enumerator](enumerate.cc) adds one odd position at a time and keeps at most five runs, excluding lengths over the indicated first-appearance bounds. It adds contributions of each new equal-colour pair by two unsigned bit shifts, one for its sum and one for its difference. For a partial word its palette masks are necessary. Use the following additional pruning test: for each colour in the fixed order, choose the earliest currently permitted even index beyond the chosen index of the preceding colour. Those greedy indices are lower bounds for the actual first occurrences. If an index exceeds the corresponding bound, or some position before that index cannot take an earlier label, no completion is possible. Any position with no permitted label is likewise impossible. The complete enumeration produces 18,110 odd words at length 158 and 15,586 at length 159. A separate run-based enumeration using interval formulae for the masks produced the same lists.

## 2. Covering the impossibilities

For each length, convert each odd word's forbidden masks to a collection of negative even-colour literals. The supplied mask subsets imply contradictions when required together with the ordinary weak even clauses. To verify every such subset at once, introduce one selector per subset, constrain each selector to imply the corresponding negative literals, and require that at least one selector is true. The stored RUP refutation proves the incompatibility of every subset, not merely a failure under a solver budget. There are 238 subsets at 158 and 205 at 159.

The [coverage check](check_coverage.py) independently recomputes every mask from all odd pairs. At 159 every candidate contains a contradictory subset. At 158 every candidate is either excluded the same way or is one of the four templates, with a checked even witness; the list is exhaustive. In particular the explicit 158 example attains the bound. The at-most-five-runs property is inherited by prefixes, so excluding 159 excludes all larger intervals.

## 3. Counting and the common even fibre

The initial $4^{34}$ odd run forbids colour 4 at every even half-index from 1 through 66. The first 66 even sites are therefore one of the 29,931 normalized four-colour words in the [verified prior catalogue](../two-odd-colours/README.md). For each seed and odd template, enumerate even positions 67 through 79, ruling out each colour at a site if two earlier distinct positions of that colour sum to it, or if its mask forbids the colour. Two tail positions cannot add to anything within this range. The [counter](count.cc) therefore computes seed-pair exclusions once, then each added tail site only updates later positions through low seed sites.

Each of the four independent counts is 3,129,006. Taking the union of their forbidden masks and repeating the count again gives 3,129,006; hence the **same** even words work with each odd template. The four templates times this common fibre give 12,516,024 canonical words. Since all five labels appear, multiply by $5!$ to obtain 1,501,922,880 labelled words. None of these assertions changes the unrestricted weak Schur number.
