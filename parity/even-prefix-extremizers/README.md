# Counting every delayed-even extremizer at length 190

If the first 66 even sites use at most four colours, [the exact maximum length is 190](../delayed-fifth-even/README.md). We now classify and count **all** 190-site extremizers under this condition:

- **6,422,865,142,023,360** colour-permutation orbits.
- **770,743,817,042,803,200** labelled colourings.

The count applies to the 66-site even prefix, not necessarily to the different family defined using 65 even sites. It does not improve the unrestricted weak Schur number.

[Proof, distance-code invariant, classification and graph-count reduction](paper.md).

Run `sha256sum -c SHA256SUMS` and `bash replay.sh` from this directory in a repository checkout with Python 3, Bash, GCC C++17 and [drat-trim](https://github.com/marijnheule/drat-trim). Set `DRAT_TRIM` if the verifier is not on your path. The sibling [verified catalogue](../two-odd-colours/README.md) supplies the normalized four-colour even prefixes. The replay regenerates the RUP formula, exhausts the distance codes, generates all fixed cores, constructs all conflict graphs directly from actual triples, and recomputes the labelled and unlabelled counts from scratch. Compact graph hints are validated against all constructed graphs.

Search terms: weak Schur number WS(5), delayed fifth colour at even indices, even prefix at 190, distance-code extremizers, exact count, independent sets.
