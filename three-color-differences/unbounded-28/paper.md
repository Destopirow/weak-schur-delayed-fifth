---
title: "A 29-point obstruction to weak three-colourings of positive difference sets"
date: "2026-12-13"
keywords: positive difference sets, weakly sum-free partition, weak Schur number, additive Ramsey theory, 29-point obstruction, exact enumeration
---

## Abstract

For a finite set $X\subset\mathbb Z$, write $D^+(X)=\{y-x:x,y\in X,\ x<y\}$. We prove that $|X|\le28$ whenever $D^+(X)$ admits a three-colouring with no monochromatic $a,b,a+b$ for distinct $a,b$. Only the differences actually present in $D^+(X)$ need be coloured. The proof has no diameter cutoff. It combines an anchored ten-point classification, a weighted arithmetic-progression argument for two exceptional shapes, and exact searches of the remaining doubling-chain cases. Each symbolic search checks specializations at which the weak relation can degenerate. The bound is not claimed sharp and does not establish a new numerical bound for the ordinary five-colour weak Schur number $WS(5)$.

## 1. Setup and endpoint reduction

Pass to a 29-element subset and translate its minimum to zero. All 28 nonzero sites are now differences of known colours. If three sites have all three edges of the same colour, their two adjacent lengths are equal: otherwise the adjacent lengths and their sum violate the weak condition. Thus every monochromatic triangle of sites is an arithmetic progression. At the origin, each set of sites of a fixed colour will be called a packet.

Here is the anchored capacity argument. Suppose all the relevant sites are to the right of distinct left anchors, and all edges into each left anchor have a prescribed colour, with these colours distinct across anchors. If $p$ is the first site, an edge from $p$ to the right in the colour prescribed at anchor $a$ must end at $2p-a$ by the triangle rule. Such a successor can occur in at most one of the prescribed colours: for two anchors $a,b$ the distances $(2p-a)-b$ and $(2p-b)-a$ are equal but would have distinct colours. Each unused colour on edges from $p$ gives a subpacket with one more left anchor. With $f$ unused colours the bound is therefore $B(0)=2$, $B(f)=2+fB(f-1)$. For a packet at zero, $f=2$ gives $B(2)=10$. The three packet sizes at our endpoint are consequently either $(10,10,8)$ or $(10,9,9)$.

We use the previously verified [ten-packet dichotomy](../README.md): a ten-site packet either has a perfect matching of edges $u\to2u$, or is a positive multiple of one of
$$E_1=\{9,10,11,12,13,14,15,16,17,18\},\qquad
 E_2=\{9,10,12,13,14,15,16,17,18,20\}.$$
The packet has colour 0. Its other two prescribed palettes have colours 1 on $\{1,2,4,8\}$ (also 11 for $E_2$), and 2 on $\{3,5,6,7\}$, with the same scale. The old-colour edges form paths since every successor doubles the position and each vertex has at most one predecessor and successor. A perfect matching implies every path has even order.

## 2. The exceptional ten-site packets

The [two-dyad restriction and cross-packet theorem](../no-endpoint-exception/README.md) exclude any second ten-packet when an exceptional ten-packet is present. It remains to exclude the nine-packet of colour 2, whose orientation is important.

For the two templates respectively, choose the central 8 or 6 sites of the exceptional packet. Write $2m$ for the chosen count. A clean column of distances from a candidate ninth-packet site into the exceptional packet has at least $m$ entries of colour 0 in these rows. The finitely many nonclean columns have an arithmetic-progression contact with a pair of exceptional sites. Their exact possible shortfalls are tabulated in the [exceptional packet proof](proof/ENINE.md). For a row of the matrix, the colour-0 entries form an independent set of the graph of colour-0 edges on the nine sites after deletion of one entry for each additional progression contact. Write $a\le4$ for this graph's independence number, verified on the remaining nine-packet words. Counting colour-0 entries in both directions forces contact weight at least $m(9-2a)>0$.

The nine-packet classification leaves numerical rays or two-scale families. A contact requires an explicit linear equation in these scales and the exceptional packet scale. Sufficient single equations are checked as whole affine families; otherwise intersect the first active equation with every later active equation and group equal ratios to meet the demanded weight. For any formal test that fails, recompute precisely the ratios at which used weak triples can degenerate. The two templates require respectively 1,292 and 18,399 affine tests, followed by 282,178 and 1,010,605 integer tests, including order and overlap rejections. All are excluded.

## 3. Matched packets with one, two or three chains

Classifying the 2,740 ten-site colour words into even doubling paths gives 54 matched types: 23, 21, 8, 1 and 1 of one through five paths respectively. When there is just one path its ten sites are fixed up to scale. Finite candidate sets contain every site that forms a monochromatic triangle with two packet sites, and every outside site that can share two such witnesses with another outside site. Outside this finite set there are at most three sites by the clean-column compatibility test. The exact pair graph on the finite set has clique number at most 13, so this branch has at most $11+3+13=27$ sites including zero.

For two or three chains, at most three outside sites can avoid a monochromatic triangle with two packet sites. The clean-column test enumerates all ternary columns with no such triangle and examines paired columns against the three progression completions. Thus 15 distinct outside sites must each use one of 135 progression witnesses (three possible positions per pair of packet sites). A necessary condition is a clique of size 15 in the graph on feasible witnesses with distinct sites and feasible pairs. Conditions that can fail only when distinct lengths coincide are recorded as exact rational equations. In two scales each such equation fixes a numerical ray. In three scales all cases with at least two independent equations lie on numerical rays; those with just one equation are checked as whole planes, with further exceptional rays treated numerically. This is a covering argument, not a search over all positions up to a preset maximum. Neither the plane search nor the exact numerical tests leave a survivor. See the [matched-packet proof](proof/PACKET29.md).

## 4. Matched packets with four or five chains

The two remaining words have five doubling dyads. Four chains have the relation joining two of these dyads and a single changed cross edge. In the five-chain word each pair of distinct dyads has one constant fresh colour across its four cross edges. The two fresh colours are complementary five-cycles on the five dyads.

An outside site whose column has colour 0 at both sites of a dyad is one of at most ten positions. Otherwise choose a nonzero entry in each dyad. Each of the $2^5$ fresh-colour assignments agrees with the fixed word on both ends of at least two pairs of dyads. In the four-chain case some columns can use the changed edge, but the only additional exceptional pattern can occur at at most four sites, as proved in the [four/five-chain supplement](proof/STARS.md). Thus at least eight sites in the five-chain case, or four in the four-chain case, force two simultaneous progression witnesses on distinct pairs of dyads.

Select the appropriate pair for each site, respecting a common representative if the pairs share a dyad. Equality of two progression completions gives one of 955 primitive linear contact rows. Five chains are covered by the three rank cases of the equations incident to a pair of dyads: a matching of rank-one incidences, a two-dimensional row span, or a three-dimensional row span with the fifth scale free. Four chains start with one fixed relation and use every feasible contact equation. For flats not immediately reduced to rays, feasibility of individual and paired progression witnesses restricts any remaining cases to lower-dimensional exceptional subspaces. In a final numerical test an old dyad witness contributes two units and a fresh witness one. Every counted site needs at least two units; the thresholds are 14 sites for four chains and 18 for five. The exact pair graph rejects the remaining candidates.

| Terminal class | Distinct normalized integer rays | Survivors |
|---|---:|---:|
| Four chains | 3,120,670 | 0 |
| Five chains, matching and rank-three routes | 1,277,821 | 0 |
| Five chains, rank-two route, first range | 83,700 | 0 |
| Five chains, rank-two route, second range | 184,778 | 0 |

The three five-chain rows are disjoint after removing duplicates in previous rows. No formal branch remains open.

## 5. Why the finite checks cover unbounded diameter

In a branch the site coordinates are linear forms in a small number of positive free scales. Prescribed colours for formally equal signed lengths must coincide. Every symbolic weak triple the test uses is a signed sum identity of three distinct formal absolute lengths. On specialization with distinct sites, all three lengths are nonzero; if their absolute values are pairwise distinct, one is the sum of the other two. Where that implication can lose a weak constraint, the equality of two lengths up to sign is an explicit linear equation. The CSP failures are propagated only away from the recorded equalities, then the exceptional subspaces are examined. Finite-radix keys are only a way to compare formal forms; coefficient bounds ensure exact comparisons. Numerical leaves use the actual positive differences. This coverage is why the theorem applies with no diameter restriction.

All endpoint alternatives are excluded, proving $|X|\le28$.

## Scope and related work

A known three-colour weak Schur partition of $[1,23]$ gives a 24-point example by taking $X=\{0,1,\ldots,23\}$. This note does not settle the attainable maximum between 24 and 28. The same repository previously proved a [30-point obstruction](../unbounded-complete/README.md) by comparing both endpoints. The 29-point proof instead uses the matrix and the doubling chains at one endpoint. Ordinary weak Schur numbers colour consecutive intervals, as in [Blanchard, Harary and Reis](https://www.emis.de/ft/19362) and [Vicenzi et al.](https://arxiv.org/abs/2611.22032). Robertson's [difference Ramsey graphs and Issai numbers](https://doi.org/10.1006/aama.2000.0678) assign colours by differences of consecutively numbered vertices and use different monochromatic obstructions. Here the allowed difference domain is an arbitrary finite integer set's positive differences, and equal summands are allowed. No global improvement to $WS(5)$ is inferred.

## Reproduction

The [replay instructions](README.md) identify prerequisites, software requirements and the exact generated-file checksums. The two endpoint lemmas have earlier independent replay packages linked above. The present computations use only Python's standard library, C++ integer arithmetic and deterministic sorting; there are no solver timeouts and no random seeds.
