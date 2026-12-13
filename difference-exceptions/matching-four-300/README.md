# A perfect old-color matching outside the two exceptional ten-start shapes

In a valid five-color weak Schur coloring of an initial interval [1,N] with N at most 300, consider ten common starts of three differently colored shifts. Mark a pair old if its positive difference uses one of the three shift colors. If the starts are not one of the two [previously classified shapes](../matching-two/README.md), then **the old graph contains a perfect matching**, consisting of five disjoint pairs on the ten starts.

The [previous result](../matching-three-643/README.md) covers matching size three. This note excludes maximum matching size exactly four, including on the first 208 integers. It does not exclude perfect matchings or prove that 208 is impossible. It does not give a new numerical bound on WS(5).

## Mathematical reduction

The directed old graph has at most one edge out of each vertex, by the old-shift equality and its crossing identity in the previous note. Its undirected version is a forest. If the maximum matching is four, take the lexicographically earliest maximum independent set, of size six. Every one of the four matching edges covers one distinct extra vertex and a distinct core vertex. Each subset of the extras therefore has at least as many old neighbors in the core as its own size. At equality, if the subset is independent, exchanging it with the corresponding neighbors gives another independent core; its earliest added vertex must not precede its earliest removed vertex. These restrictions remain necessary at every intermediate projection.

The exact affine enumerator starts from 2,074 pure six-point color words. It adds four extra sites, retaining only the necessary ordered degree, matching, progression, shift, and palette conditions. The resulting 1,205,074 records reduce by row and column Hermite operations to 38,056 families (ranks 1, 2, or 3). Scale by the common divisor of the normalized positions. Compulsory shifts are integer linear combinations of those positions; if a third shift is not compelled by any old edge, it is simply omitted as a relaxation. Thus the restriction to multiples is sound even when that unused shift is not divisible by the common scale.

Enumerate the resulting primitive integer parameters under the strict coordinate inequalities and test possible site palettes. This leaves 14,502 geometry-and-constraint records for length at most 300 and 433 for length at most 208, which are exactly the leading records in the sorted catalogue. The occurrences need not have a uniquely determined palette, so the CNF uses a sitewise superset of allowed labels. A selector enforces the live prefix and these allowed labels. At a site admitting both fresh colors, the selector directly forbids the three nonfresh labels; the live-prefix clause already requires one color. Every relevant real coloring would satisfy the resulting formula.

The 16 blocks of the full catalogue all have independent RUP refutations. The first alone excludes matching four up through length 208.

## Replay

Needs Python 3, Bash, gzip and [pinned drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985).

    sha256sum -c SHA256SUMS
    export DRAT=/absolute/path/to/drat-trim
    bash replay.sh prefix
    bash replay.sh

The first command checks the manifests; the prefix command verifies the 208 prefix (the proof is about 191 KiB); the last checks all 16 blocks for 300. No SAT solver is needed. The complete geometry generation is available through the accompanying C++17 sources, with the certified family list and projections supplied as compressed intermediate files.

Keywords: weak Schur number WS(5), 208, 300, three shifts, perfect matching, weakly sum-free, lattice projection.

    bash replay-geometry.sh            # regenerate the bounded projections
    bash replay-geometry.sh --full     # regenerate the affine families as well

The full replay was independently regrouped into different shards. Its final family table was byte-identical, and all 16 refutations were separately checked with rearranged Boolean clause order. For a fast check focused on WS(5) at 208, the prefix replay is sufficient once the catalogue is verified.
