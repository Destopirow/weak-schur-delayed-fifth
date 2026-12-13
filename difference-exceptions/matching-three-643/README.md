# Three shifts, ten starts: no maximum old matching of size three

Consider a valid five-color weak Schur coloring of an interval of length at most 643. Fix three differently colored shifts and ten common starting positions. Call an edge old if its positive difference has one of the three shift colors. The maximum matching size of the old edges is **never exactly three**.

Combined with the [classification when the matching has size at most two](../matching-two/README.md), this means that the starts have one of the two known position shapes or **at least four pairwise disjoint old edges**. It does not exclude matching size at least four, and does not change the numerical bounds on WS(5). The earlier unconditional [length-644 exclusion](../../recursive/README.md) makes the result applicable to every interval admitting a valid five-coloring.

[Proof note (PDF)](note.pdf) · [Full method](METHOD.md) · [Generated catalogue](out/catalog7-643.json)

## Geometry replay

    bash replay-geometry.sh

Use Python 3, Bash, and a C++17 compiler. The script produces 6,758 ordered seven-point color words, 501 planar records (248 after exact duplicate removal), and the 1,410 primitive cases in the checked catalogue. A separate integer row-lattice implementation reduces the 501 rows to 43 parameter families and independently reconstructs precisely the same catalogue. See [METHOD.md](METHOD.md) for the alternate commands. No case has compulsory sites all within an interval of length 213; that part is arithmetic alone.

## Boolean proof replay

The five RUP files cover all 1,410 indexed geometries in consecutive blocks of 282. The verifier uses the independently written encoding in src/independent_cnf.py and [pinned drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985). Neither replay needs an external SAT solver. The proof files are provided in a separate [open archive](https://github.com/Destopirow/weak-schur-delayed-fifth/tree/7e8989ff7d496ab40aafb58955fd1f45f8426d4f) ([download ZIP](https://github.com/Destopirow/weak-schur-delayed-fifth/archive/7e8989ff7d496ab40aafb58955fd1f45f8426d4f.zip)). Extract the ZIP, then run:

    bash replay-proofs.sh /path/to/extracted/archive

The replay checks the outer manifests, reconstructs the inner tar and verifies all five RUP certificates in a scratch directory. The proof archive is kept out of main to keep its source checkout small.

Keywords: WS(5), weakly sum-free, shifted intersections, old-color matching, ordered affine geometry, exact lattice enumeration, RUP.
