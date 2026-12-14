---
title: "The Five-Colour Weak Schur Number Is at Most 641"
subtitle: "An unrestricted endpoint refutation with independently checked RUP and CakeML certificates"
author: "Destopirow research notes: Weak Schur five"
date: "14 December 2026"
keywords: [weak Schur number, WS(5), five colours, weakly sum-free, SAT certificate, LRAT, CakeML]
header-includes:
  - '\usepackage{microtype}'
---

**Abstract.** We prove that no five-colour weak Schur colouring of
$[1,642]$ exists. The formula keeps 123 endpoint sites; translated
patterns with distinct labels bound deficits in the unobserved
interval. For each projected cut, only one retained witness per
non-ignored exceptional event is needed. The resulting fixed formula
has 401,932 variables and 1,416,807 clauses. Its refutation was checked
both by a strict reverse-unit-propagation checker and, on the identical
linear trace, by the formally verified CakeML checker. Combined with
the published construction of length 207, this gives
$207\leq WS(5)\leq641$; the exact value remains open.

## 1. Translated patterns and exact deficits

A weak colouring forbids one colour on all of $a,b,a+b$ for
positive distinct $a,b$. The number $WS(5)$ is the largest $N$ for
which $[1,N]$ admits such a colouring with five colours.
A pattern $P$ gives distinct colours $c_i$ to distinct offsets
$i$, with minimum offset zero. Let $T(P)$ be the set of starts
that realise the pattern in $[1,N]$; let $f$ be the number of
unused colours. Set $B(0)=2$ and $B(f)=2+fB(f-1)$.

**Lemma 1.** $|T(P)|\le B(f)$. If $T(P)$ is nonempty, let $p$ be
its first start. For another start $x>p$, if $x-p$ has an old
colour $c_i$, then $x-p,p+i,x+i$ form a single-colour sum.
Therefore $x-p=p+i$ and $x=2p+i$. Two such starts associated
with distinct offsets $i,j$ would give two different colours
at the site $2p+i+j$. Hence there is at most one such old-colour
start. Each unused colour on $x-p$ yields an enlarged pattern,
with extra offset $-p$ before normalisation. This proves the
recurrence by induction, including the case $f=0$.

Put $D(P)=B(f)-|T(P)|$. Fix an offset $h$ not in $P$ and condition
on the guard $\chi(|i-h|)=c_i$ for all $i$ in $P$. If $x\in T(P)$
and $x+h$ is in range and has an old colour $c_i$, then one of
$x+h=2(x+i)$ and $x+i=2(x+h)$ must hold. Thus the only candidate
starts for old colour $c_i$ are $h-2i$ and $i-2h$. Also enumerate
the starts at which $x+h$ is out of range. An event is the list
of facts giving occurrence of $P$ at that start and, for an old
in-range colour, the required additional fact about $x+h$.
At each start at most one event holds, since colours are unique
and the in-range and out-of-range cases are disjoint. Events
with the same fact lists are deduplicated. Every remaining
start is an occurrence of exactly one enlarged pattern
$P_{h,r}$, with $r$ unused and with offsets renormalised.
Consequently, if $e$ events hold, under the guard we have

$$D(P)=2-e+\sum_{r\text{ unused}}D(P_{h,r}).$$

## 2. Soundness of the fixed endpoint formula

Set $N=642$ and $L=41$. The visible sites are $1,\dots,82$
and $602,\dots,642$. The formula gives each visible site
exactly one colour, includes every ordinary weak constraint
wholly inside the projection, and fixes the names of colours
by order of first appearance on the prefix. It does not
constrain when the fifth colour is first used. Assign each
auxiliary threshold its actual truth value in a genuine
colouring. For a singleton of colour $c$, its deficit is
$130-|\chi^{-1}(c)|$, and the five singleton deficits sum to
8, so no such deficit can exceed 8.

The common boundary rows and short pair tests are as in the
[length-643 proof](../length-643/README.md). In particular, at
singleton offset $h=\pm d$ the guard is $\chi(d)=c$.
If $\beta$ sites of colour $c$ are lost at the corresponding
$d$-site boundary, the only in-range old-colour event counts
$[\chi(2d)=c]$. Thus the row requires the singleton deficit
plus $\beta+[\chi(2d)=c]$ to equal two plus the child deficits.
The stored partial sums and bounds are consequences of this
identity. For negative second offsets in the short pair tests,
the occurrence at the boundary $x=-h$ is forced by the guard;
if no other event holds, the parent deficit is at least one.

For a general cut, ignore some set $I$ of candidate events and
specify a lower bound $m_r$ on some unused-colour child deficits.
If each unignored event fails, the deficit identity proves
$D(P)\ge 2-|I|+\sum_r m_r$. In the projected form a list of
visible facts meets every unignored event's fact list. If all
listed visible facts fail, every unignored event fails, even
when some of its other sites are unobserved. The clause states
that either the guard fails, a listed fact holds, a child
threshold fails, or the parent threshold holds. When the
parent is a singleton and the requested threshold exceeds
8, its last literal is identically false and is omitted.
Here the projected guards can use distances up to $2L$.
This widens the reach of the recursive tests without requiring
new directly observed sites beyond the head and tail already
defined.

## 3. Reconstruction and contradiction

**Theorem.** $WS(5)\le641$.

The ledger has 8,344 short pair tests and 329,460 recursive
cuts. Independent arithmetic checks reconstruct the event
lists using the two equal-addend equations above, verify
coverage of every required event, and independently build the
new projected clauses. With 1,226 repeated literals removed
in place, the independent and reference formulas agree
clause by clause in the same order. There are 401,932
variables and 1,416,807 clauses.

The public refutation archive is a Glucose 4.1 RUP trace. A
separate untrusted conversion constructs explicit propagation
hints. Discarding unused inference lines leaves 4,771,994
additions, including the empty clause. The identical linear
trace was checked against the fixed CNF by an independent
strict RUP checker and by CakeML's formally verified
`cake_lpr`. Both accepted. The solver verdict, hint-generating
code, and trimming code are not trusted premises. The formal
check is a check of the Boolean refutation; the arithmetic
reduction is separately justified above and in the reconstruction.
Since a real colouring would extend to the formula, no real
colouring of $[1,642]$ exists. Any longer colouring would have
such a prefix. The lower bound 207 has not changed.

**Reproduction.** The [verification record](verification.txt)
gives formula and certificate digests, counts, and tool pins.
The [repository instructions](README.md) regenerate the formula,
check the independent reconstruction, and verify the certificate
without rerunning the search.

**References.** P. Bornsztein, *On an extension of a theorem of
Schur*, Acta Arithmetica 101 (2002), 395–399.
R. Vicenzi et al., [*FunSearch and Structured SAT Search for Weak
Schur Partitions*](https://arxiv.org/abs/2611.22032) (2026).
Y. K. Tan et al., [*cake-lpr: Verified Propagation Redundancy
Checking in CakeML*](https://doi.org/10.1007/978-3-030-72013-1_12)
(2021).
