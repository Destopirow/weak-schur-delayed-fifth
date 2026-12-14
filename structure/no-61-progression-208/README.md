# A W59/V69 obstruction and no 61-term monochromatic progression at 208

**Results.** Every weak five-colouring of [1,N] with N≥197 has at most **60 consecutive monochromatic sites**. On [1,208], every monochromatic arithmetic progression has **at most 60 terms**; for steps 2 and 3 the limit is 59. These are necessary structural constraints, not attainability assertions. The unrestricted numerical bounds are still 207≤WS(5)≤641.

The certificate excludes a two-row distance code W,V over four colours in which:

1. W has length 59 and is a weak Schur colouring (there is no monochromatic x<y, x+y=z within W).
2. V has length 69 and for all its positions i<j with lag d=j−i at most 59, if V_i=V_j then W_d has a different colour.

This is an independent constraint problem; no assumptions about the reconfiguration component, the 35 anchors, or the existence of a 208-site colouring are used.

An [exact follow-up](../exact-distance59/README.md) excludes even V61 and gives a matching V60 witness. The V69 refutation below is the original proof of the progression result; both certificates remain available.

## Why the distance code controls progressions

### The last possible consecutive block

The [previous long-interval lemma](../only-long-interval/README.md) proved that any 61 consecutive sites of one colour in a legal five-colouring on [1,N], N≥197, must be [60,120]. Suppose their colour is c. Sites [1,59] cannot have c: use differences of two points in the block, chosen as 60+d and 60 for d=1,…,59. Sites [121,189] cannot have c because each is a sum of two distinct points in [60,120]. Restrict the remaining four colours to [1,59] and [121,189], respectively. Repetition with lag d on the second row forbids that colour at site d in the first row, since d<121 gives distinct addends. This is the excluded W59/V69 code. Thus the candidate block does not exist.

### Step three on [1,208]

Suppose c colours a+3j for 0≤j≤59. Necessarily 1≤a≤31. If 3 divides a, division by 3 gives a monochromatic 60-term interval in [1,69], which contains the sum of its own two smallest elements and is impossible. Otherwise the first 59 multiples of 3 avoid c by taking differences in the progression. Since WS(4)=66, there is a least index q with 3q coloured c, with 60≤q≤67.

For integers j from -floor((208+a)/3) to 59-q, the sites |a+3j| are distinct positive integers in [1,208] and avoid c. In detail:

- The distinct pair sums from the progression equal 2a+3t for t=1,…,117. Under j=-a-t these rule out c on the signed track from j=-floor((208+a)/3) through j=-a-1.
- Differences between the progression and 3q rule out c from j=-q through j=59-q. A repeated-addend case cannot arise because the first site's residue is nonzero modulo 3, so neither the difference nor twice the first site can match the multiple 3q. The two ranges overlap or meet.

For two track indices at distance d, the corresponding absolute values have sum or difference 3d. They are not multiples of 3, so any resulting weak triple uses distinct sites. Their ordered colours are consequently a V-row for the W-row obtained from the multiples of 3 below 3q. The track length is 60-q+floor((208+a)/3). If q=60, it is ≥69, contradicting the new W59/V69 certificate. If q≥61 it is ≥62; take W of length 60 and use the [existing J(4)=60 distance-code bound](../no-64-progressions/README.md). Thus step three allows at most 59 terms. Step two was already bounded by 59; for steps at least four the interval [1,208] provides the elementary bound 52.

## Reproduction

Download the [certificate bundle from the release](https://github.com/Destopirow/weak-schur-delayed-fifth/releases/tag/ap60-certificate) and unzip its three files into this directory. Run:

```sh
sha256sum -c ASSET-SHA256SUMS
bash replay.sh
```

The build uses GNU C++17 and Python 3 standard library. For the RUP check use [drat-trim](https://github.com/marijnheule/drat-trim); set `DRAT_TRIM=/path/to/drat-trim` if not installed on the command search path. Assertions must remain enabled. A full archive replay performs three independent checks:

- Recompute the grouped W59 catalogue with a verifier that builds pair-to-third-position exclusions directly from the additive hypergraph. Each search branch processes its forced singleton moves; the low-dimensional frontier collapses to Cartesian boxes only when no remaining possible same-colour triple has an unfixed addend. A triple with both addends fixed would already be forbidden by propagation. Colour permutations are reduced by assigning one representative unused colour. Groups use the first 16 *positions* under canonical colour names; at least three colours occur there, by WS(2)=8, so no residual ambiguity among two unused colours remains when placing the missing fourth colour. The verifier matched all 307 groups and support entries, sharing 773,410,999 canonical words. The reference implementation (also bundled as source) additionally reproduced all 203 groups and 73,855 group-level unsupported pairs of the earlier W60 calculation.
- Regenerate the full CNF from additive triples, lag constraints, first-occurrence naming, and exactly the unsupported colour assignments (10 single assignments, 917 pairs) derived from the complete W59 catalogue. The independent generator matches its 14,568 clauses as a multiset. Pair-level constraints need only hold for actual W; there is no inference that any independent set of these pairs must extend to a full W.
- Independently replay the full compressed resolution proof. The 49,139,320-byte RUP trace was accepted; the checker reports zero RAT lemmas and marks 516,277 core RUP lemmas. No SAT solver is required to verify it.

The two published replays are computer-assisted, not a claim of Lean formalization. The known 207-site constructions are from Rowley and [Vicenzi et al.](https://arxiv.org/abs/2611.22032).
