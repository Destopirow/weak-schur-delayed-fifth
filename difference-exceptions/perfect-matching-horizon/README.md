# Perfect old-matchings near the start of a weak Schur partition

## An exact extension profile

Let a valid five-colour weak Schur partition of [1,N] contain ten common starts X of three differently coloured translates X, X+a, X+b, with 0<a<b. A pair of starts is old when its positive difference uses one of the three translate colours. Require that the ten starts have a perfect matching consisting of old pairs, and that all thirty translated positions lie in [1,H]. Let M(H) be the largest possible N under this requirement; N itself is not bounded by H.

| Cutoff H | Exact M(H) |
| --- | --- |
| H≤79 | No instance |
| 80≤H≤105 | 121 |
| 106≤H≤125 | 144 |

The length-121 case at cutoff 80 is the [earliest geometry](../first-perfect-matching/README.md). The length-144 case with cutoff at most 125 has a unique geometry, with offsets (0,7,46), starts {7,13,16,17,22,26,32,41,51,60}, and five old edges (7,60), (13,26), (16,32), (17,41), (22,51). Its last fixed position is 60+46=106. [144-position witness](witness144.txt).

## Consequence for the search at 208

In any valid weak Schur five-colouring of length at least 145, if all thirty positions of the three translates are at most 125, the ten starts must have one of the two [previously classified shapes](../matching-two/README.md). Indeed, restrict to [1,125] and apply the [matching-four exclusion](../matching-four-300/README.md), together with the earlier results for smaller matching sizes. Any other shape would have a perfect matching, but the extension profile rules that out by length 145. This argument does not assume any upper bound on the length of the whole colouring.

The same statement holds on the multiples d,2d,…,125d if N is at least 145d: the restriction to multiples of d, after rescaling, is itself a weak Schur colouring. In particular it would apply to d=1,…,4 in a length-643 instance. This does not hold automatically on a translated arithmetic progression. Nor does it give an unrestricted exclusion of length 208 or rule out a perfect matching using positions outside the stated range.

## Enumeration and proof

For each 1≤a<b≤H−10, each possible old edge (x,y) has y=2x+s for one shift s in {0,a,b}. If its difference belongs to the shift-s colour, the addends in (x+s)+(y−x)=y+s must be equal; otherwise the sum would be forbidden. Also, if a difference lands on the union of the three translates, it must land at x+s rather than at another translated start. All remaining differences must use only the two other colours. Thus a clique of five compatible candidate edges, with disjoint starts, yields a candidate for the required geometry. At H=125, the geometric tests leave 28,471,572 candidate matchings; exactly 5,884 pass the necessary two-colour restriction on fresh differences (all weak sums among the fresh differences are checked).

Each row of the matching file has columns a,b followed by its five matching edges, using absolute positive positions. The extension table gives a zero-based row index, the first length containing the geometry, the last possible length, and the first length with no solution. For a geometry that has no completion even at its first length, the reported last possible length is one less than that first length and is just a sentinel. The next two columns record discovery conflicts and computational time, which play no role in verification. If a last-length witness exists it is stored in the final column. Of the 5,884 geometric candidates, 80 have a completion at their first supported length. A direct verifier checks all their witnesses, and an exhaustive domain-based search proves all 5,884 extension failures at the corresponding next lengths. Restriction to a prefix then excludes every larger length for each geometry.

The search branches on one remaining multi-colour domain, assigning each of its colours in turn. A weak-sum hyperedge forbids a common colour. If two vertices have that colour fixed, the search removes it from the third; if the third already has it fixed as well, the branch is impossible. Every pruned branch is therefore inconsistent, and every unpruned assignment is included. The geometry enumerators use different pruning, pair order and two-colour propagation. A third, simpler implementation checks pair compatibility and runs a separate fresh-difference test, without using the third-edge pruning masks. The proof does not require trusting the SAT solver that found the candidate extension table.

## Replay without a SAT solver

    sha256sum -c SHA256SUMS
    bash replay.sh
    bash replay.sh --independent
    bash replay.sh --simple           # slow, separate geometry and colour passes

Requires a C++17 compiler with the GNU standard library, Python 3, and gzip. The independent invocation replaces the original fused enumeration with a separate implementation based on forbidden third positions for ordered pairs of starts. The slowest invocation uses only direct compatibility tests rather than those masks. The proof and archived witnesses can be replayed on an ordinary CPU.

Keywords: weak Schur number WS(5), weakly sum-free partition, perfect matching, three shifts, finite extension.
