# At most 29 points for weakly three-colored differences of diameter at most 643

Let D(X) be the set of positive differences of a finite integer set X. If D(X) partitions into three weakly sum-free palettes and the diameter of X is at most 643, then **|X| ≤ 29**. The result even holds when the diameter after dividing distances by their gcd is at most 643. It gives neither a 29-point construction nor a better unconditional bound on WS(5).

**Application to two shifts.** In a five-color weak Schur coloring, let X be common starting positions for two prescribed shifts with two distinct assigned colors. If X has 32 points and diameter at most 643, then at least three disjoint pairs have their difference in the two prescribed colors. Otherwise a vertex cover of at most two points in the forest of such pairs could be removed, leaving 30 points with only three colors on their differences.

[Proof note (PDF)](note.pdf) · [Full mathematical and implementation details](METHOD.md) · [Unbounded-diameter result and underlying ten-point classification](../README.md)

## Replay

Run from this directory with Python 3.10+, Bash, and a C++17 compiler (GCC was tested). This is finite enumeration, not a SAT solver run or a heuristic search. It took approximately 13 CPU minutes for the seven final branches on the original run, in addition to generating the residual packet catalogue.

    sha256sum -c SHA256SUMS
    bash replay.sh

The script works in a fresh scratch directory and leaves the archived evidence unchanged. It recomputes the catalogue of 1,892 primitive rays, reconstructs every joint endpoint cover and rechecks necessary coloring conditions. To run only the endpoint cover with the archived catalogue: `bash replay.sh --use-archived-rays`. Neither mode requires a network connection. The final output totals 4,305 diameter records, 1,109,999 complete covers (974,575 primitive, counted with repetition across packet configurations), and zero survivors. The logs can be checked independently with `python3 -B src/q30summary.py`; doing so checks coverage and counts, not the enumeration itself.

For prior context see [Bornsztein (2002)](https://doi.org/10.4064/aa101-4-6) and [Eliahou et al. (2012)](https://doi.org/10.1016/j.camwa.2011.11.006). We did not find this finite-diameter exclusion in the sources consulted. This is a reproducible research note, not a journal-reviewed result.

Keywords: weak Schur number WS(5), three colors, weakly sum-free positive differences, finite diameter, doubling pairs, shifted pattern.
