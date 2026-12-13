# Both endpoints cannot have a singleton nine-point remainder

Suppose a 30-point integer set has its positive differences coloured with three weakly sum-free colours. At either endpoint its 29 distances divide into colour groups of sizes 10, 10 and 9. Every ten-group is either partitionable into doubling pairs (distances t and 2t from that endpoint) or has an exceptional type E1 or E2; there is [at most one exceptional group per endpoint](../../two-exception-endpoint/README.md).

**It is impossible at both endpoints to partition the nine-group into four doubling pairs and one singleton.** This exclusion has no diameter bound. The case with no exceptional group was already handled by the [unbounded singleton result](../README.md); the additional cases here allow one exception at one end or one at each end. The result does not settle all unbounded 30-point cases or change the bounds on WS(5).

The later [stronger endpoint theorem](../../no-endpoint-exception/README.md) eliminates exceptional packets in any putative 30-point set outright. This independent finite catalogue is retained as a reproducible alternative for the exceptional branches treated here.

## Finite catalogue from paths

Normalize the endpoint coordinates to 0 and 1. Mark a site on a side if it is that side's endpoint, belongs to that side's exceptional group, or is that side's singleton. A marked site is not in a doubling pair on that side. The arguments in the [parent proof](../proof.md#geometry) make the remaining doubling graph a union of alternating paths and possibly a single doubled edge on {1/3,2/3}.

A path between two marked sites on the same side has odd length; in the distance coordinate viewed from that side, a directed arm of length a ending at the sink maps x to 2^a x − A(a), where A(a)=floor(2^(a+1)/3). If the endpoints have distances up and uq from the common side for scale u, equality at the sink gives

    (2^a p − 2^b q)u = A(a) − A(b).

An opposite-side path has even length (including an isolated site with one mark of each side). If the endpoint distances from their own sides are up and vq, respectively, equality at the sink in the two complementary coordinates gives

    (2^a p)u + (2^b q)v = 1 + A(a) + A(b).

The special divergent midpoint component cannot connect exceptional marks: when present it is the path between the two extreme endpoints, and those endpoints cannot simultaneously have opposite-side packet marks.

* **One exceptional group:** its ten marks can meet at most four other marks, so at least three paths connect exceptional marks to one another. There are 23 edges in total. One of those three paths has odd length at most seven, giving the scale u exactly. There are 314 candidates for E1 and 304 for E2.
* **One at each endpoint:** at least eight of the internal paths join two of the twenty exceptional marks. There are 18 edges in total, so one such path has length at most two. The exact normalized equation check proves that six disjoint pairs of marks cannot all yield the same equation; therefore at least three of the eight exceptional-mark paths have an equation different from the shortest path's. A genuine solution makes those equations consistent; two distinct normalized equations here are consequently linearly independent. At least one of the independent alternatives has length at most six. Enumerating the two coefficient rows fixes u and v, giving 167,497 E1/E1, 157,276 E1/E2 and 147,504 E2/E2 candidates. Reflection reduces the list to this order. The check independently re-enumerates the normalized rows and tests the disjoint-pair condition.

## Complete geometric and colouring checks

For each pair of rational scales the coordinates are multiplied by three times their common denominator and 2^30. This suffices for thirds and for every possible inverse doubling step in a path on at most 30 vertices. The search places all known marks, then processes one uncovered side of one already chosen point, adding a partner at half or twice its distance or allocating the free singleton mark of that side. Unplaced paths after this process can only connect two unallocated singleton marks, since all other marks have already been placed. Unplaced cycles can only be the unique doubled edge described above.

The numbers of complete covers for the five types are 272, 60, 82, 45 and 0. Using a 17-point subset without a three-term progression rules out all but 17 complete records. For those 17, the verifier tries every relative permutation of the right packet's palette and checks every weak-sum relation in the full difference set, by exact propagation and branching. None admits a colouring.

There are also two partial records with a whole singleton-to-singleton path still unplaced. For each, enumerate the two inverse arms at its unknown sink. Each of the 17 possible affine families is excluded by a 17-point progression-free subset away from finitely many exact progression parameters. The verifier handles every special parameter separately, either by detecting a coincidence of required points or by finding an actual 17-point progression-free subset. This also covers all choices about the optional doubled edge.

    sha256sum -c SHA256SUMS
    bash replay.sh
    bash replay.sh --full    # regenerate the geometric covers, then compare

The first replay runs independently coded rational-scale and final-case checkers with no SAT solver. Full regeneration also needs a C++17 compiler with support for `__int128`, and can take several minutes.
