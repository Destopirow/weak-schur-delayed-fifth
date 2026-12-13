---
title: "Sharp monochromatic progression and interval bounds in weak five-colourings of [196]"
date: "2026-12-13"
keywords: weak Schur number, monochromatic integer intervals, exact classification, prefix-delay, RUP
---

## Theorem

A monochromatic interval of consecutive integers in any weak
five-colouring of $[1,196]$ has length at most **65**. At equality
the interval is exactly **$[70,134]$**, and its entire colour
class is $[67,68]\cup[70,134]\cup\{136\}$. There are
**2,306,640** such partitions up to colour permutation
(**276,796,800** labelled colourings). The maximum length of a
monochromatic arithmetic progression of any positive step is
also **65**, with the same unique maximizing progression.
For every $197\le N\le258$, no weak five-colouring of $[1,N]$
contains a 65-term monochromatic arithmetic progression.

## Proof

In a weak colouring, $d$ cannot have the colour of two sites
$x,x+d$ of that colour unless $x=d$. Suppose that
$I=[a,a+64]$ is monochromatic with label $c$. For $1\le d\le63$
there are at least two choices for $x$ within $I$, at most one
of which equals $d$, so no such $d$ has label $c$. At $d=64$
there is a single pair with $x=a$. Thus 64 also excludes $c$
unless $a=64$.

We exhaust the exceptional case $a=64$ by normalizing the four
other labels on $[1,63]$, using all weak Schur clauses on $[196]$,
and requiring label 4 on $[64,128]$. The first certified RUP
refutation rules this out. In every other case $[1,64]$ uses
only the other four labels. A second RUP refutation excludes
the fifth label appearing at 65; a [previously certified
refutation](../../reconfiguration/closed-196-prefix/README.md)
excludes it appearing at 66. Consequently the word is one of the
classified length-196 delayed-fifth extremizers whose first 66
sites use four colours. The label $c$ is their fifth colour.

In that class, label 4 is allowed only on
$[67,68]\cup[70,134]\cup\{136\}$ and is forced at $67,68,136$ by the exact site palettes. The
only interval of length 65 in this set is $[70,134]$. Thus equality corresponds exactly to the
maximum-size fifth class, of size 68. The independent-set and
skeleton enumerations in the companion result both give
2,306,640 for this count. In particular such a colouring exists.
A longer interval would contain at least two length-65 intervals
with different starting points, contradicting uniqueness.

To replay the additional refutations, enumerate normalized
weak four-colour prefixes of lengths 63 and 64. Each is split by
its first 16 entries and all buckets are reunited as exact
marginal palettes. The generated formulas have 980 variables
and respectively 50,033 and 50,023 clauses, including the
specified fifth-label units. Both RUP tapes are provided; the
catalogue generation is independent of the proof-generation
solver.

## Maximizing over all progression steps

A 66-term arithmetic progression inside $[1,196]$ has step at
most 3. Step 1 has already been ruled out. If a step-2 progression
is even, dividing by two gives a monochromatic interval
$[a,a+65]$ in the weak colouring on $[1,98]$; then $a\le33$ and
the distinct-addend triple $a,a+1,2a+1$ is inside that interval.
If a step-2 progression is odd, none of its positive differences
$2,4,\ldots,130$ can use its colour (the smaller progression
term is odd and the difference even). This excludes that label
on the first 65 even sites, contradicting the
[exact 190 ceiling under that condition](../../parity/delayed-fifth-even/README.md).

The only 66-term step-3 progression is $1,4,\ldots,196$.
Write $c$ for its colour. All positive differences
$3,6,\ldots,195$ avoid $c$ (each smaller progression term is
$1$ modulo 3). The distinct sums of $1$ with
$4,7,\ldots,193$ also avoid $c$ at $5,8,\ldots,194$.
Let $W$ be the 65-letter word on the former list and $V$ the
64-letter word on the latter. Form a new length-196 word
$Wc^{67}V$. Its middle $c$-block occupies $[66,132]$ and
is the only place where $c$ occurs. Sums of two distinct
$W$-indices cannot reach the $V$-block and are valid inside
$W$ by scaling. A $W$-index $i$ plus a $V$-index $132+j$
can only land at $132+j+i$; the corresponding actual
triple is $3i,5+3(j-1),5+3(j+i-1)$, with distinct addends,
so it cannot be monochromatic. Sums of two $V$-indices exceed
196, and sums of two distinct new $c$-positions exceed 132.
This constructs a valid word whose first 65 sites avoid the
fifth colour, but whose site 66 uses it, contradicting the
[65-to-66 prefix rigidity](../../reconfiguration/closed-196-prefix/README.md).
A block of length 65 was already witnessed. The argument below
rules out a non-unit step at equality.

## A separate consequence for larger intervals

For $N\ge197$, a monochromatic interval of length 64 would
exclude its label from all of $[1,62]$ by the same two-pair
argument. The [certified $M(62)=196$ bound](../../README.md)
then gives a contradiction. Thus any valid weak five-colouring
of length at least 197 has no length-64 monochromatic block.
Moreover a length-63 block, if any, must start at 62: the
two-pair argument excludes its label on $[1,61]$, and lag 62
excludes it on 62 unless the block starts exactly there.

## Excluding non-unit steps already at 65 terms

We first use a small checked distance-code lemma. Let $W$ be
any weak four-colouring of $[1,64]$, and call a four-colour
word $V$ compatible if equal labels in $V$ at lag $d$ forbid
that label at $W_d$ whenever $d\le64$. Then $|V|\le60$.
For the upper bound, use the weak-colouring clauses for $W$,
its rigorously enumerated prefix palettes, and the lag exclusions
for a 61-letter $V$. The [replay](code_bound.py) regenerates this
formula and the RUP tape refutes it. A checked 60-letter witness
makes the bound tight.

We consider a 65-term progression of colour $c$ in a weak
five-colouring of $[1,N]$ for $196\le N\le255$.
Step $d\ge4$ cannot fit. At step 2 in the even sites, division
by two gives a monochromatic interval $[a,a+64]$ in
$[1,\lfloor N/2\rfloor]$, with $a\le63$. Hence its distinct
triple $a,a+1,2a+1$ contradicts weakness. For the odd sites
write $O_i=\chi(2i-1)$ and let the block be $O_j,\ldots,O_{j+64}$.
Its positive differences exclude $c$ on the first 64 evens.
Because $N>190$, the [65-even theorem](../../parity/delayed-fifth-even/README.md)
then forces $\chi(130)=c$. If $j\le32$, two distinct terms of
the block at odd indices $j$ and $66-j$ sum to 130, impossible.
Thus $33\le j\le64$, using $N\le255$. In that range
$O_{i+65}=c$ for every $1\le i\le32$, so
$130+(2i-1)=2(i+65)-1$ forbids $c$ on the first 32 odd sites.
Together with the even exclusions this makes the first 64
integers use just the other four colours. If $N\ge197$, this
contradicts the $M(62)=196$ bound. If $N=196$, the first
colour class that avoids the prefix is the fifth class in the
component classification (the 64-to-66 exclusions proved
above), so $69$ cannot carry $c$. Yet $j$ is at most 34 at
196 and the block includes $O_{35}=\chi(69)$.

Now take step 3 and initial position $a\le N-192\le63$.
If $3$ divides $a$, scaling gives the same distinct triple as
in the even step-2 case. Otherwise the differences
$3,6,\ldots,192$ exclude $c$ on the rescaled word
$W=(\chi(3i))_{i=1}^{64}$. The sums of two distinct terms of
the progression fill the residue class $2a\bmod3$ from
$2a+3$ to $2a+381$ in steps of three, when within $[1,N]$.
If $a\le9$, the first 61 of these sums are within $[1,N]$
because $2a+183\le a+192\le N$. They give an old-colour
word $V$ of length 61. Its equal-colour lag pairs are compatible
with $W$: their actual difference is $3d$ at lag $d$ and the
smaller term is in a nonzero residue, so the two addends are
always distinct.

If $a\ge10$, then $N\ge202$. By $WS(4)=66$ the weak word
on the first 67 multiples of 3 cannot avoid $c$. Thus
$\chi(3q)=c$ for **some** $q\in\{65,66,67\}$.
For $y>0$ with $y\equiv -a\pmod3$ and $y\le3q-a$,
the number $3q-y$ belongs to the progression: it is congruent
to $a$, ranges from $a$ to at most $3q-1$, and
$3q-a\le191<192$. The addends $y$ and $3q-y$ are distinct
because their residues differ. Hence every such $y$ avoids
$c$. Since $a\le q$, these exclusions meet the part starting at
$2a+3$ supplied by the sums, with no gaps in that residue
class; its upper endpoint is beyond $N$. All sites of this
nonzero residue class up to $N$ thus avoid $c$, and there
are at least 61 of them. The first 61 again give an old-colour
word $V$ compatible with $W$. Both cases contradict the
distance-code lemma. This excludes non-unit step for all
$196\le N\le255$.

## The endpoint cases 256 through 258

A second code exclusion states that a weak four-colour prefix
of length 63 admits no compatible four-colour code of length
65, testing only lags at most 63. Its [formula generator](code_bound_63.py)
and checked RUP proof are included. This also gives an independent
alternative proof for the exceptional consecutive block
$[64,128]$ at length 196: its colour is absent on $[1,63]$
by differences and on $[129,196]$ by sums. The first 65 sites
of the latter interval would be an impossible code, since
their smaller term is larger than any tested lag.

The odd step-2 argument continues to work for $N\le258$:
$j$ is now at most 65, and for $33\le j\le65$ every
$i+65$ with $1\le i\le32$ still belongs to $[j,j+64]$.
For an even step-2 progression, the previous small-sum
contradiction leaves only starts $t=64,65$ after division
by two. Its colour $c$ is absent on even indices 1 through 63
by differences. By $M(62)=196$, one of the first 32 odd
indices $i$ must have colour $c$ (otherwise the first 64
integers omit $c$). For each odd index $j$ between $t$ and
$t+64$, the even index $i+j-1$ lies in the monochromatic
block if $j\le t+65-i$, and $j-i$ lies in it if $j\ge t+i$.
These two ranges cover the interval because $i\le32$.
Thus all 65 odd sites there omit $c$. They exist: when
$t=64$ they require odd index 128, available at 256, and when
$t=65$ the even block requires $N\ge258$, supplying odd
index 129 too. These odd sites are a compatible code against
the first 63 evens, contradiction.

For step 3 the same proof works: the largest possible start
is 66, and in the nonzero residue case the start is at most
65, still at most the forced $q$. At step 4 the only possible
starts are 1 or 2. Its differences exclude the progression's
colour on the first 64 multiples of 4. For start 1, sums of
distinct terms exclude its colour at $6,10,\ldots,246$,
providing the forbidden 61-code off the multiples of 4.
Start 2 requires $N=258$. Two odd sites in different residues
modulo 4 cannot both have the progression's colour: their
positive difference is $2$ modulo 4, lies in the progression,
and is even and hence distinct from the smaller odd term.
Thus at least one entire odd residue class avoids that colour.
It contains at least 61 sites and again yields the forbidden
61-code. Step 5 or more cannot fit. We do not claim the theorem
above length 258.

The [known 196 witness from Eliahou et al.](https://doi.org/10.1016/j.camwa.2011.11.006)
already attains 65. The result here is the universal upper bound,
unique placement and all-extremizer count, not the construction
of a longer unrestricted weak partition.
