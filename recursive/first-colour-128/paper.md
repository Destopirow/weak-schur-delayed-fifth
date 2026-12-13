---
title: "A conditional upper bound on the class of 1 in weak five-colourings"
date: "2026-12-13"
keywords: weak Schur numbers, first colour class, 128, translated intersections, distinct summands
---

**Claim.** Let $\chi$ weakly colour $[1,N]$ with five colours. If $\chi(1)\ne\chi(2)$ then the colour class of 1 has size at most 128. Here weak means avoiding monochromatic $a,b,a+b$ only for $a\ne b$. The claim is an upper bound, not an assertion of sharpness.

Suppose the first colour $A$ occurs at least 129 times and truncate at its last position $t$. The whole class is retained, $t\ge129$, and $\chi(t)=A$. Rename colours in order of first appearance within the observed initial window, so $A$ and $\chi(2)$ have labels 0 and 1. We use only sites $1$ through $24$ and $t-11$ through $t$.

## Shift capacities

Let a pattern $P$ prescribe different colours $c_i$ at distinct offsets $i$, with minimum offset zero, and let $C_P$ count starts where the pattern occurs. If $P$ has $s$ colours, let $B(0)=2$ and $B(f)=2+f B(f-1)$; then $C_P\le B(5-s)$. To see this, fix the least start $p$. A larger start $x$ whose gap from $p$ has an old colour $c_i$ must satisfy $x-p=p+i$ or else $(x-p)+(p+i)=x+i$ is a forbidden weak triple. At most one such old-colour exception can occur: two starts $2p+i$ and $2p+j$ would force the common site $2p+i+j$ to have both colours. Each unused gap colour creates a new translated pattern by adjoining offset $-p$, giving the recurrence.

Define the deficit $\lambda_P=B(5-s)-C_P$. For any extra offset $h$ within distance 12 of each original offset, suppose all guards $\chi(|h-i|)=c_i$ hold. For starts $x$ with $x+h$ outside the interval, mark the boundary event. At an inside start, an old colour can occur at $x+h$ only if $\min(x+h,x+i)=|h-i|$ for its corresponding anchor $i$. That identity specifies the start, and the event includes the old-colour fact at $x+h$. Count the actual events as $e$. All other starts create a fresh-colour child, hence
$$
\lambda_P=2-e+\sum_{\text{fresh }c}\lambda_{P+(h,c)}.
$$
Here child patterns are translated back to minimum offset zero. The assumed large first colour gives $\lambda_{\{(0,A)\}}\le1$, since $B(4)=130$; we impose no restriction on the sum of deficits of the other four colours. This is the translated-intersection recursion used for the [ordinary upper-bound project](../length-643/README.md).

## Why a fixed window suffices

Only shifts with total width at most 12 need be considered. All guard differences are at most 12. In an inside old-colour exception the smaller of $x+i,x+h$ equals a gap at most 12, and the other anchors are within 12 of this smaller site. Thus all its positions are at most 24. Outside events lie in the first or last 12 positions. Any weak triple entirely on observed positions is either all low, or has one low addend and one high addend with a high sum; the cases and distinctness are unchanged when the final 12 sites are translated. Thus the observed constraints are uniform for all $t\ge129$, and the scripts can use a nominal endpoint 129 or 650 without assuming the actual word has either length.

## Two verification routes

The standard-library program [origin_pure.py](origin_pure.py) considers both cases for whether site 5 has colour $A$. It propagates impossible site colours from weak triples and first-occurrence order, and uses patterns with up to three anchors. If there are $E$ still locally possible events and the children have certifiable lower bounds $l_Q$, the parent deficit has lower bound $k=2-|E|+\sum l_Q$. A known upper bound $U$ on the parent gives child upper bound $U-k+l_Q$. When $U=k$ all still possible events must actually occur. If only one guard fact remains unset and $k>U$, that guard is impossible. Unused tests and omitted children can only weaken the inference. The two site-5 cases are both contradictory.

An independent check based on [shift-tests.json](shift-tests.json) constructs the necessary SAT clauses, then verifies a 68-byte deletion-free RUP refutation by its own unit propagation in [check_rup.py](check_rup.py). It uses the same mathematical identities, but a separate implementation and a different proof route. The cutoff $\chi(1)\ne\chi(2)$ is essential to the stated proof. The unrestricted bound on the first colour class already established in this repository is 129; no new global bound on $WS(5)$ is asserted here.
