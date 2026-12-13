# The 65-even and 66-even extremizers at length 190 coincide

For a weak five-colouring of the integers 1 through 190, if at
most four colours occur on the first 65 even positions, no fifth
colour can first occur on even position 66 (integer 132).
Consequently the extremizers for the 65-even and 66-even prefix
restrictions are **the same set**, with exactly **6,422,865,142,023,360**
orbits up to colour permutation. This conclusion concerns the even
subsequence, not the first appearance of the fifth colour anywhere
in the word. We make no claim about equality at shorter lengths.

[Proof and methods](paper.md) · [HTML with MathML](paper.html) ·
[Original 190 maximum](../delayed-fifth-even/README.md) ·
[Complete extremizer census](../even-prefix-extremizers/README.md).

Run `bash replay.sh` with Python 3, Bash, gzip, GNU coreutils, GCC
C++17 and [drat-trim](https://github.com/marijnheule/drat-trim) installed.
For a non-default verifier path set `DRAT_TRIM`. The proof archive
is content-addressed and downloaded separately. The replay regenerates
all seven formulas and checks every proof in RUP-only mode.

Search terms: weak Schur number WS(5), delayed fifth colour at even
positions, 65 vs 66 even prefix, equality of extremizer families,
190, distance-code census.
