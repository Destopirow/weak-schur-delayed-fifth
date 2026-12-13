---
title: "Sharp monochromatic progression thresholds at 194–196 and a global 65-term obstruction"
date: "2026-12-13"
keywords: weak Schur number, monochromatic arithmetic progression, signed distance code, exact census, RUP
---

Write $P(N)$ for the maximum length of a monochromatic
arithmetic progression of positive step in any weak five-colouring
of $[1,N]$. Weakness means forbidding monochromatic $x,y,x+y$
only when $0<x<y$. We prove
$$P(N)=\min(\lfloor N/2\rfloor+1,68)\quad(1\le N\le194),\qquad P(195)=67,\qquad P(196)=65.$$
and that no weak five-colouring of **any length $N\ge197$**
contains a 65-term progression. At 194, 195, and 196 the attaining
progressions are uniquely the intervals $[67,134]$, $[69,135]$,
and $[70,134]$, respectively, with 32,714,496, 7,770,444,
and 2,306,640 full colour-permutation orbits. This is a structural
constraint, not a new numerical upper bound for $WS(5)$.

## Signed distance codes

Let $W=(W_1,\ldots,W_{63})$ be any weak word on four labels.
A word $V$ on the same palette is compatible if a pair of
equal entries $V_i=V_j=c$ forbids $W_{j-i}=c$ whenever
$j-i\le63$. No compatible $V$ has length 61. To check this
we generate the four-label one-hot formula for $W,V$, include
ordinary weak triples and normalized first appearances on $W$,
and impose these lag constraints; a separate exhaustive prefix
catalogue also supplies safe marginal palettes for $W$.
The 496-variable, 12,251-clause formula has a checked RUP
refutation. The existing [60-letter witness for prefix length 64](../longest-monochromatic-block-196/proof/center64-60.word)
gives sharpness by dropping the last prefix letter: only lags
through 59 occur in the witness.

Suppose now that the first 63 multiples of $h$ avoid a colour
$c$ in the full weak five-colouring. Every signed arithmetic
window of length 61
$$
 |r+jh|, |r+(j+1)h|,\ldots,|r+(j+60)h|
$$
of distinct positive values within $[1,N]$ must hit $c$,
provided $r\not\equiv0\pmod h$. Indeed, two equal old labels
at lag $\ell$ would forbid that label at $\ell h$. If the
signed terms have the same sign, their absolute values differ by
$\ell h$, with distinct addends because the smaller term is
off the multiples of $h$. If they have opposite signs, the
absolute values sum to $\ell h$, and are distinct by assumption.
A 61-window missing $c$ is therefore impossible by the code
bound. The same conclusion holds for positive windows of
multiples of $h$ starting beyond $60h$; these do not have
opposite signs, and the smaller site exceeds every tested lag.
For the finite cover we use signed sequences with
$1\le r\le\lfloor h/2\rfloor$, taking only the positive half
when $2r=h$, together with on-axis windows starting at least
at $62h$. All are valid tests; it is not necessary to use all
possible tests.

## Global exclusion at and above length 197

A convenient elementary ceiling is $WS(5)\le650$ (see the
[Leaps in Bounds entry for $WS(5)$](https://leapsinbounds.org/constants/weak-schur-5/)). To see it,
consider a translated pattern with distinct offsets $i$ carrying
distinct colours $c_i$, and normalize its smallest offset to
0. If $p$ is its first occurrence and $x>p$ is another, a
difference $x-p$ of an already assigned colour $c_i$ forces
$x=2p+i$: otherwise $x-p,p+i,x+i$ form a forbidden weak
triple. For two such different offsets, the two occurrences would
put different colours on the same site $2p+i+j$. Thus there is
at most one such exception. For each unused colour of $x-p$,
adjoin offset $-p$ in that colour and then translate to normalize.
With $f$ unused colours, the occurrence bound is therefore the
recurrence $B(0)=2$, (B$f$=2+fB(f-1)). A single colour class
has $f=4$, so size at most 130. This supplies the 650 ceiling
used here without requiring the newer bound on the full weak
Schur number.

For a putative 65-term progression of colour $c$, start $a$
and step $d$, it is enough to consider the valid prefix of
length $n=\max(197,a+64d)$. The bound 650 restricts us to 2,980
placements, with $1\le d\le10$. Begin with the progression as
the set $A$ of forced $c$-sites. For distinct $x<y$ in $A$
remove $x+y$ and $y-x$ from further use in colour $c$ when
in range and the resulting weak triple has distinct addends.
Reject placements already containing such a triple.

Every candidate colour-$c$ set must also hit the following
sets, when the scaled positions exist:
- the first 67 positive multiples of each $h$, by $WS(4)=66$;
- the first 64 positive multiples of $h$ when $n\ge197h$,
  by the [verified four-colour prefix-62 threshold](../../README.md)
  after scaling, since omitting $c$ on the first 64 implies
  omitting it on the first 62;
- each of the tested 61-windows from the signed distance lemma
  for those $h$ where the first 63 multiples already cannot
  be colour $c$ under the initial bans.

The [exact enumerator](eliminate.py) branches on the smallest
unhit set, choosing some allowable $c$-site there, and then
removes new incompatible sites. Empty unhit sets are contradictions.
When an earlier branch choice is omitted in later branches, this
just partitions by the first chosen site from that set. The search
is exhaustive and has no time or node cutoff. It need not colour
the other four labels; this is a relaxation, so an exhausted case
is a valid exclusion. Exactly two relaxations survive:
$(d,a)=(4,6)$ and $(4,10)$.

For either surviving placement, in the original colouring the
first 64 multiples of four avoid $c$: each is a difference of a
pair of the progression, whose smaller member is $2\bmod4$
and thus distinct from its difference. Also $10,14,\ldots,262$
are all $c$-sites. The [last relaxation](emit_corners.py) uses
only those 64 multiples and the 131 odd sites
$\{|1+4j|:-65\le j\le65\}$ of the prefix through 262.
The multiples form a weak four-colour word. The odd sites use
five labels. Two odd sites of the same old label forbid that
label on the corresponding multiple, by the signed-lag rule.
Two odd sites both of colour $c$ are forbidden when their sum
or positive difference belongs to $10,14,\ldots,262$.
The resulting 911-variable, 37,521-clause formula has a checked
RUP refutation, excluding both placements. This proves the
global assertion.

## Exact thresholds below 197

For a weakly sum-free set $C\subseteq[1,N]$, positive differences
from its least element meet $C$ at at most one site (the
equal-addend exception). Thus $2|C|-2\le N$. For $N\le133$
an upper interval of size $\lfloor N/2\rfloor+1$, which is
itself weakly sum-free, attains equality, and the complementary
prefix of length at most 66 is four-colourable.

For $134\le N\le196$, no monochromatic progression of 69 terms
fits at step three or more. At step 1 the first 67 sites would
all avoid its colour by the two-distinct-pair difference test,
contrary to $WS(4)=66$. At step 2 an all-even progression
rescales to a long interval with a small first term, giving an
internal triple; an odd progression would exclude its colour
at the first 67 even indices. This proves the 68 cap.
For lengths 134 through 194, the known [194 construction](https://doi.org/10.1016/j.camwa.2011.11.006)
with interval $[67,134]$ attains it. At 194 a 68-term
attainer has step 1 by the same parity tests; differences
exclude its colour from 1 through 66 and exclude 67 as well
unless it starts at 67. Thus the placement is unique. Its
full extremizers are exactly the pairs consisting of a weak
four-colour prefix of length 66 and its compatible 60-letter
tail, with the middle interval all in the fifth colour.
There are 32,714,496 such pairs.

At 195, the only possible 68-term interval would likewise be
$[67,134]$; its tail through 195 would be a 61-letter code
over its old palette, prohibited. A 67-term all-even progression
still gives an internal triple. A 67-term odd progression
starting at odd index $j$ would exclude its colour on the
first 66 even indices; it must start at $j\le32$, so taking
the odd terms at indices $j,68-j$ also excludes it at even
index 67. Thus a 67-term progression has step 1.

Differences in a 67-term interval exclude its colour on
$[1,65]$, and at 66 as well unless the interval starts
exactly at 66. Starts 66 and 67 give old-colour suffixes $[133,195]$ and $[135,195]$,
respectively, by distinct sums within the assumed middle block.
Each suffix has more than 60 sites and is a compatible code
against the first 63 positions, which is impossible. Otherwise 67 has the interval colour
by $WS(4)=66$. Start 68 would adjoin 67 and create the
forbidden 68-term interval. A start $a\ge70$ forces 68 and
69 to be old colours, since $a\le129$ and $67+68$ and $67+69$
both land inside the interval. The four-colour catalogue shows that the only
possible old label at either 68 or 69 is label 0 in normalized
first-appearance order, testing just the distinct sums from
the first 66 integers. Then $1+68=69$ would be monochromatic.
So the only start is 69.

The entire fifth class in this case is $\{67\}\cup[69,135]$;
distinct sums with 67 exclude its colour on 136 through 195.
Position 68 is old label 0, and a 60-letter old tail remains.
The extra restrictions over the 194 counting procedure are
precisely the tests against old label 0 at 68: sums of two
distinct prefix sites must not hit 68 in that label.
A sum involving 68 and a lower old site lies in the middle
interval, and with 68 twice the two addends are equal. Thus
the compatible pairs satisfying this one extra test are
sufficient. There are exactly 7,770,444, with explicit
witnesses independently checked by [direct counting](count_194_195.py).
The length-196 classification and its 2,306,640 extremizers
are covered by the [companion theorem](../longest-monochromatic-block-196/README.md).
