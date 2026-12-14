---
title: "A 63-term upper bound for monochromatic progressions in long weak five-colourings"
date: "2026-12-13"
keywords: weak Schur numbers, 64-term monochromatic progression obstruction, signed distance codes, exact search, RUP
---

A weak five-colouring of $[1,N]$ forbids monochromatic
$x,y,x+y$ for distinct positive $x,y$. We prove that **if
$N\ge197$, every same-colour arithmetic progression has at
most 63 terms**, regardless of its step. This is an upper
bound, not an equality assertion about every $N$.

## A short prefix and signed windows

A weak four-colour prefix $W$ of length 62 has no compatible
61-letter word $V$ on the same palette. Compatibility requires
$V_i=V_j=c$ to exclude $c$ at index $j-i$ of $W$. The
[RUP certificate](README.md) uses two sets of extra constraints
on $W$: exact per-site marginal palettes and bans on pairs
which co-occur in none of the normalized length-62 prefixes.
The [replay](build64.py) regenerates those pair bans without
using the SAT solver, by taking the union of paired supports
across all exhaustive prefix buckets. A 60-letter example follows
from the [64-prefix witness](../longest-monochromatic-block-196/proof/center64-60.word)
by truncating the prefix at 62, since lags are then at most 59.

If the first 62 multiples of $h$ all avoid a colour $c$, then
every 61-site window in an eligible signed sequence
$|r+jh|$ must hit $c$. We use $0<r\le h/2$, selecting only
positive arguments when $2r=h$, and keep the terms whose absolute
values are in range. On equal signs, two equal old labels would
give a distinct-addend triple via their positive multiple-of-$h$
difference; on opposite signs, their sum gives that triple.
The absolute values are distinct because either $2r\not\equiv0\pmod h$
or we kept one half. For the on-axis sequence of multiples, use
windows starting at $62h$ or later, so every smaller term
exceeds every tested lag. These are the same signed constraints
as in the [65-term result](../progression-thresholds/README.md),
but with a shorter prefix.

## Cover of all placements

Use the elementary $WS(5)\le650$ ceiling from that result.
If the first 64 terms of a monochromatic progression start
at $a$ with step $d$, keep just the prefix of length
$n=\max(197,a+63d)$. There are exactly 3,035 cases with
$a+63d\le650$. For each, start with the required $c$-sites
and exclude their distinct sums and legitimate positive
differences in colour $c$.

Among any first 67 multiples of $h$ in range there must
be a $c$ by $WS(4)=66$. If $n\ge197h$, we strengthen this to
the first 62 multiples by scaling and the [certified delayed-fifth
threshold](../../README.md). Finally, when no candidate $c$
lies on the first 62 multiples, impose the signed-window
requirements above. These necessary sets are searched by
choosing, in every unmet set, the first selected still-available
site, disabling earlier choices in subsequent siblings.
Extra $c$-choices update the bans from distinct sums and
differences. This complete single-colour relaxation leaves
the six cases
$(d,a)=(3,8),(3,10),(3,11),(4,6),(4,10),(4,14)$.
No timeouts or unknown leaves are treated as exclusions.

## The six remaining cases

For the step-three cases, the first 63 multiples of 3 are
not $c$ (differences of the given progression).
In fact no multiple $3k$ can be $c$. Otherwise the 64 sites
$|3k-a-3j|$ for $0\le j\le63$ would all avoid $c$:
they are positive and in range, and the progression term and
$3k$ have different residues modulo 3 so the difference
does not create an equal-addend exception. Their absolute
values are distinct because $2a\not\equiv0\pmod3$.
They form a signed distance-code window against the first 62
multiples of 3, impossible by the lemma. Thus the entire
multiples-of-3 subword is old, and we may normalize its four
labels and apply its exact marginal palettes. The three
remaining full weak-colouring formulas with the forced $c$-sites
are refuted independently.

For the step-four cases, the first 63 positive multiples of
4 avoid $c$ by differences of the full original progression.
All three starts share the prescribed $c$-sites
$14,18,\ldots,258$ in the prefix through 258. Retain only the
multiples word and the signed sequence $|4j+1|$ for
$-64\le j\le64$, which is exactly the set of odd sites through
257. The signed lags give old-colour pair bans; two odd sites
cannot both carry $c$ when their sum or positive difference
belongs to the shared progression. Parity excludes a repeated
addend. As before, forbid all globally unsupported old pairs
on the prefix. This 897-variable, 42,962-clause necessary
relaxation has a checked RUP refutation, closing all three
placements.

The unconditional numerical bounds on $WS(5)$ are unaffected.
