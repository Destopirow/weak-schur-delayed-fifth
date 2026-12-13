# Three weak colours on positive differences

**Current upper bound: 28 points with no diameter restriction.** See the [29-point obstruction and complete replay](unbounded-28/README.md). The [earlier bound of 29 points](unbounded-complete/README.md) and its independent verification remain available, alongside the 30-point result below.

## Earlier unrestricted 30-point bound

Let D(X) be the positive differences of a finite set of integers. If D(X) splits into three weakly sum-free sets, then **|X| ≤ 30**, with no restriction on diameter. Distinct summands are required for a forbidden triple. This improves the simple recurrence bound of 31 for this difference-set question. It does not prove that 30 is attainable or improve the numerical bounds on WS(5).

[Proof note (PDF)](note.pdf) · [LaTeX](note.tex) · [Prior rigidity calculations](../difference-rigidity/README.md)

The earlier [finite-diameter result](diameter-643/README.md) excludes 30 points if the diameter is at most 643. It does not assume or assert sharpness at 29.

## Replay of the earlier bound

From the repository root, the main proof requires only Python 3:

    python3 three-color-differences/geocheck31.py

It reconstructs the rational support and checks that no 31-point cover exists. The final output is NO COVER, 176 calls, with the two partial closures of size 13. The underlying ten-point classification is reproducible separately using the previous rigidity code.

A second route uses a small proof and [drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985):

    python3 three-color-differences/any31.py /tmp/ws-31.cnf
    gzip -dc three-color-differences/any31.core.gz | drat-trim /tmp/ws-31.cnf -I -w -U

The independent check rebuilds the ratio and support lists independently and uses python-sat==1.9.dev27 to produce a refutation for a second encoding:

    python3 three-color-differences/independent.py /tmp/ws-31-independent
    drat-trim /tmp/ws-31-independent.cnf /tmp/ws-31-independent.drat -I -w -U

[Proof SHA-256](SHA256SUMS).
