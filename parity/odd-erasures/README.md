# Odd-site erasures in five-colour weak Schur partitions

An erasure removes an odd site and every triple that touches it. All even sites remain. Write $O_h$ for the largest interval length allowing at most $h$ erased odd sites and at most two colours on the retained odd sites. Write $H_h$ for the version requiring exactly two actual retained odd colours, both also present on even sites.

The [zero-erasure thresholds](../two-odd-colours/README.md) are $O_0=133$, $H_0=98$. Here we prove $O_1=O_2=133$ and $H_1=104$. The hypotheses are additional restrictions; no new numerical bound for unrestricted $WS(5)$ follows.

On an ordinary colouring of ([1,134]), the first statement shows that at least three odd sites are outside any chosen pair of colour classes. The second statement uses a prefix chosen by when the second odd colour first occurs on evens, so it does not assume overlap is inherited by an arbitrary prefix.

- [Research note](paper.md)
- [Length-104 witness](witness-104-e1.txt)
- [CNF generators](prefix.py) and [adaptive generator](adaptive.py).

Run the following from this directory in a checkout with Python 3, gzip/xz, Bash and [drat-trim](https://github.com/marijnheule/drat-trim). Set `DRAT_TRIM=/path/to/drat-trim` if it is not on your path.

    sha256sum -c SHA256SUMS
    bash download-proofs.sh
    bash replay.sh

The [pinned proof archive](https://github.com/Destopirow/weak-schur-delayed-fifth/tree/2b6d3680181b6bb4c108687abe6e47b3e52ad409) downloads anonymously. The downloader verifies each archive part, the reconstructed archive, and all 35 extracted proof streams. The replay regenerates the DIMACS formulas, checks all proofs, forces the extremal template at length 104, and runs the independent counter. The formulas and source code are available on the main branch without downloading the proofs. Whole replay can take tens of minutes on one core.


Search terms: weak Schur number WS(5), weakly sum-free partition, parity, odd-site erasure, two odd colours, overlap of odd and even colour classes.
