---
title: "Sharp parity thresholds after odd-site erasures in weak Schur colourings"
date: "2026-12-13"
keywords: weak Schur, weakly sum-free colourings, parity, odd-site erasures
---

An interval $[1,N]$ is weakly coloured when all monochromatic solutions $x+y=z$ have $x=y$. We allow up to two erased odd sites; all even sites, and all other odd sites, remain coloured. A constraint whose positions include an erased site is ignored. This is a relaxation of colouring every position and merely permitting a few odd sites to use a colour outside a designated pair.

**Theorem 1.** If retained odd sites may use at most two of the five colours after at most two arbitrary odd erasures, the exact maximum length is 133.

**Theorem 2.** After at most one odd erasure, if two colours actually occur on retained odd sites and both also occur at even sites, the exact maximum length is 104.

The first lower bound colours all odds alike and colours the evens, after dividing them by two, by a weak four-colouring of $[1,66]$. The second lower bound is the supplied 104-site witness. Only site 1 is erased, the other odds use exactly 0 and 1, and both colours occur on evens. The witness checks every remaining triple directly; in this particular example the erased position can also be coloured 2, 3 or 4 without producing a weak triple.

## Common encoding

If odd sites $2i-1$ and $2j-1$ for $i<j$ have the same colour, matching even sites forbidden in that colour have halved indices $d=j-i$ or $d=i+j-1$, when present. These are the difference and sum cases; all remaining possible weak sums use only even positions and are tested directly. Name the odd candidate colours 0 and 1, sort them by their first appearance among evens, and independently sort colours 2, 3 and 4 by their first even appearances. If some latter colours are missing, put them last. For each odd $i$ use a Boolean $b_i$ for colour 1, and $z_i$ for erasure. Write $A_{d,c}$ for the statement that even site $2d$ has colour $c$. For each available $d$, the two clauses are
$$
\neg A_{d,0}\lor z_i\lor z_j\lor b_i\lor b_j,\qquad
\neg A_{d,1}\lor z_i\lor z_j\lor\neg b_i\lor\neg b_j.
$$
For one erasure require $\neg z_i\lor\neg z_j$ for each distinct pair.

Three elementary occupancy constraints follow from the smaller weak Schur numbers $WS(2)=8$, $WS(3)=23$ and $WS(4)=66$ of [Blanchard, Harary and Reis](https://www.emis.de/ft/19362). In halved even coordinates, the first 24 multiples of a positive step, when all present, meet any two designated colours; the first nine multiples meet any three designated colours. All five colours occur within any full halved even prefix of length 67. These facts follow by dividing the selected positions by the step and using the respective known constants. The encodings use only occupancy constraints on fully present even prefixes, and explicit witnesses for presence of both designated colours.

## Fixed prefix and two-erasure refutation at 134

At $N=134$ there are 67 even and 67 odd sites. At most two retained odd colours can be renamed 0 and 1, adding an unused candidate if necessary. All five colours are present on the evens, so both designated colours can be put in first-occurrence order. Combining the clauses above with the weak even subsequence constraints yields the 469-variable, 15,334-clause formula reproduced by [prefix.py](prefix.py). The stored reverse-unit-propagation derivation refutes this formula. The property is hereditary under prefix restriction, so a longer valid word cannot occur either.

For the stronger upper bound with up to two erasures, replace the pairwise cardinality clauses by a clause prohibiting every three erasure bits from all being true. The 29,346 rows in [two-erasure-assumptions.txt](two-erasure-assumptions.txt) specify positive or negative halved even indices: a positive sign means colour 0 at that index; a negative sign means colour 1. The clauses forbidding these rows are proved, not assumed. Group at most 1,000 rows at a time. Include all odd clauses, require one row-selector literal to hold, and use each selector to imply all the listed even facts of that row. An UNSAT proof for this formula simultaneously shows that none of those facts can hold together on any one row in a valid word. The proof is allowed to leave out all even-only constraints, which can only make refutation harder. The final CNF uses the even clauses and all the now-justified negated rows. Its refutation proves the claim. The [independent generator](two_erasure_chunks.py) recreates all 31 formulas from the text rows. This also implies the one-erasure upper bound; the separate one-erasure certificate is retained as a short replay.

Consequently every full weak five-colouring of $[1,N]$ for $N\ge134$ has at least three of its first 67 odd sites outside any chosen pair of labels. The lower bound of 133 for the complete one-colour-odd construction needs no erasure.

## Adaptive prefix for 104

The extra overlap condition is not generally hereditary under restriction to the first 105 positions. Start with any valid hypothetical interval of length at least 105 with retained odd colours 0 and 1 and assume both occur on evens. Order 0 and 1 by their first even appearance. If colour 1 first appears at even index $j_1$ after halving, take $q=\max(52,j_1)$; then $52\le q\le67$. The upper bound follows because if the original even set reaches 67, all five colours already appear by then. The chosen interval ends at $\max(105,2q)$ and has $\max(53,q)$ potential odd sites.

With variables $e_i$ for active even sites, require an active even prefix with at least 52 entries. For $i>52$ impose $e_i\Rightarrow\neg A_{j,1}$ for all $j<i$. Require both designated colours to appear on active evens. Every even colour predicate implies that its site is active; an active even requires exactly one colour. The odd-pair clauses all apply for $j\le53$; for $j>53$ add guard $\neg e_j$. At absent even indices all colour predicates remain false. This formula accepts any valid hypothetical word's chosen prefix, even if a colour that appeared on odds in the full word is not actually used among the retained prefix odds. The relaxation is safe for an upper bound.

The resulting 536-variable, 16,601-clause formula reproduced by [adaptive.py](adaptive.py) has the supplied deletion-free RUP refutation. It excludes all original lengths at least 105 at once. Together with the verified witness, this proves the second theorem.

## Classification and enumeration at 104

In the same normal form, let $E$ mean that the first even site of colour 0 is 48, and the only even site of colour 1 is 102. Let $O$ mean that 1 is erased, odd sites 3 through 51 and 101 and 103 have colour 1, and odd sites 53 through 99 have colour 0. Two fixed-length CNFs add respectively $\neg E$ and $E\land\neg O$ to the base constraints. The two RUP refutations checked against the formulas from [template104.py](template104.py) force both conclusions. Conversely a weak even assignment with $E$ is sufficient: colour-0 odd sites have maximum difference 46 and minimum sum 108; colour-1 odd sites have maximum difference 100, and all their sums are either at most 100 or at least 104.

The first 23 halved even indices use only the other three colours, giving exactly three normalized prefixes. After setting the sites required by $E$, choose the colours at halved indices 25 through 28, 49, 50 and 52. The remaining even indices lie in 29 through 48. No sum of two of these is within the interval, and their gaps lie in the first 19 indices. Thus each remaining one-colour conflict is tested by two indices and the already coloured gap. The independent [counter](count_overlap104.py) propagates all monochromatic constraints on the fringe before counting by this binary graph.

| Normalized 23-site prefix | Erased orbits |
| --- | ---: |
| `00101110220222202212101` | 74,106,619 |
| `00101110220222220212101` | 25,508,612 |
| `00101110220222222212101` | 95,922,240 |
| Total | 195,537,471 |

All five colours occur, giving 23,464,496,520 labelled erased words. Every erased word has exactly three valid completions using a third odd colour at position 1: no other odd site has that colour so no new monochromatic triple containing 1 is created. The two principal odd colours have multiple occurrences, hence they and the erased position are intrinsic to the completion. This yields 586,612,413 completed orbits, or 70,393,489,560 labelled words in this specific regime.

## Checking and scope

The compressed proofs consist of DIMACS clause additions. Some even-only clauses were discovered by testing whether the restrictions on the two retained odd colours produce an inconsistent binary implication system under erasures. Such cuts are not trusted axioms: the proof derives every needed cut from the original guarded clauses. The public check depends only on the explicit formulas and the proof checker, not on trusting the search or the projected SAT formula. This note strengthens the [zero-erasure parity constraints](../two-odd-colours/README.md). The ordinary interval problem, as in [Vicenzi et al.](https://arxiv.org/abs/2611.22032), is not settled by these restricted thresholds.
