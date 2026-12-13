# A closed recolouring component of delayed-fifth weak five-colourings at length 196

For weak five-colourings of [1,196], allowing only four colours on
the first 65 or 66 **integers** yields exactly the same family.
With labels normalized by first occurrence, this entire family of
**5,811,834,458,136,097,782** words is a single connected component
of the full graph with legal one-site recolourings as edges. The
120 label permutations yield disjoint components of that same size.

The fifth label begins at 67, occurs only at 136 beyond 134, and
has between 38 and 68 sites. Each of these sizes occurs. This
classifies a restricted family at length 196, not all 196
partitions, and does not solve the unrestricted weak Schur number.

[Paper](paper.md) · [MathML HTML](paper.html) ·
[Exact colour-class size and distance distributions](data/distributions.json) ·
[83 direct witnesses to every possible site-label pair](data/witnesses.txt).

Run `sha256sum -c SHA256SUMS` and `bash replay.sh` in a checkout
with Python 3, Bash, gzip, GNU coreutils, GCC C++17 and
[drat-trim](https://github.com/marijnheule/drat-trim). Set `DRAT_TRIM`
if necessary. The default replay tests the three RUP proofs,
regenerates the skeleton and hypergraph reductions and checks all
distributions. Set `SLOW_INDEPENDENT_COUNT=1` to add full enumeration
of the per-skeleton independent-set counts, which takes longer.

Search terms: weak Schur number WS(5), Eliahou 196 partition, closed
one-site recolouring component, delayed fifth colour, extremal
census, colour-class frequencies, six-point spine.
