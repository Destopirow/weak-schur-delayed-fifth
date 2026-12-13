---
title: "A rigidity theorem at the 190-site delayed-even maximum"
date: "2026-12-13"
keywords: weak Schur number, parity, exact extremizer count, 65-even prefix, 66-even prefix, RUP
---

Let $E(p)$ be the largest weak five-colourable interval with at
most four colours on the first $p$ even positions. Our [earlier
note](../delayed-fifth-even/paper.md) establishes $E(65)=E(66)=190$.
The [66-even census](../even-prefix-extremizers/paper.md) counts all
its extremizers. The maximum alone does not identify the families:
the 65-even condition allows a fifth label at actual site 132.
We show that this remaining case is impossible at length 190.

Write $W_i=\chi(2i)$. The normalized prefix $W_1,\ldots,W_{65}$
uses exactly four labels because $WS(3)=23$, labelled by their
first appearances, and the candidate $W_{66}$ has label 4. The
exhaustive [prefix support generator](../delayed-fifth-even/supports.cc)
enumerates all 574,939 relevant normalized prefixes, split into
seven groups by the first 16 labels of the normalized weak
four-colour word. Taking per-site allowed sets inside each
group is a relaxation. In addition, forbid the generated pairs
of first-65 even choices that never co-occur in the group and
the generated early-to-late pairs of old-label even choices
without support from even-only sums of two distinct prefix
positions. Each putative 190-word belongs to one group and must
satisfy all its bans.

For each group assemble the ordinary weak five-colour CNF on
$[190]$, ordered first appearances on the 65-prefix, group-specific
bans and the unit $W_{66}=4$. The formulas use 950 Boolean variables
and 48,353, 48,456, 47,421, 47,436, 47,518, 47,491 and 47,518 clauses
respectively. All seven have checked RUP refutations. The
[replay](README.md) regenerates the groups and bans, checks formula
hashes, and checks each refutation against the corresponding formula.

It follows that every 65-even extremizer also obeys the 66-even
restriction, and the converse is immediate. The earlier census
therefore counts both families: 6,422,865,142,023,360 orbits or
770,743,817,042,803,200 labelled colourings. This neither covers
all weak five-colourings at length 190 nor supplies a bound for
the 64-even condition.
