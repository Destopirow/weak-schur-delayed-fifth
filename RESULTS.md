# Five-color weak Schur number WS(5): checked results and search barriers

**Status: 207 ≤ WS(5) ≤ 643. The exact value is open.** Here a valid coloring of `[N]` forbids `a+b=c` in one color when `a<b`. Equal addends are allowed. This is not the ordinary Schur number `S(5)`.

| Checked result | What this rules out | What it does not rule out |
|---|---|---|
| [Recursive endpoint certificates](recursive/README.md) | Every five-coloring of `[644]` and any larger interval, with no restrictions on color classes | Any length from 208 through 643 |
| [Delayed fifth color](README.md) | A valid coloring of `[197]` in which the first 62 positions use at most four colors; the restricted maximum is 196 | A fifth color first appearing by position 62 |
| [Recoloring component and anchor distance](reconfiguration/README.md) | Searching by legal one-position recoloring from either public 207 witness and then appending one position cannot reach 208; any 208 witness must already disagree on at least 13 of the 145 component anchors on `[207]`, in the paper's common label convention | Other components, or searches that allow intermediate violations or multiple simultaneous changes |
| [Local word recognition](reconfiguration/windows/README.md) | Recombining only the component’s allowed seven-site windows, without fixed source positions, cannot give a valid coloring of length 208. With start residues modulo four retained, width five also suffices. | Colorings that introduce new local windows; the shortest sufficient widths are not determined |
| [Two period-four intervals](reconfiguration/periods/README.md) | Requiring period four on both [48,71] and [102,125], with all colors free, gives maximum 207 and exactly 22,050,552,472 length-207 orbits | Different, weaker, or absent periodicity hypotheses |
| [One-conflict recoloring barrier on 208 positions](reconfiguration/one-defect/README.md) | From Rowley’s specified one-conflict extension, no path of single-position moves with at most one monochromatic weak Schur triple reaches zero conflicts | Other starts, multi-position moves, or paths that allow at least two conflicts |
| [Two monochromatic anchor blocks](reconfiguration/anchor-blocks/README.md) | Any length-208 coloring that keeps at least two of the five fixed-coordinate blocks monochromatic, in any labels | Colorings that split four or all five blocks |
| [One exception across two anchor blocks](reconfiguration/anchor-blocks/one-exception/README.md) | Any length-208 coloring with fewer than two off-majority positions in the union of any two frozen blocks | Colorings satisfying this necessary condition |
| [Stronger anchor separation and block guards](reconfiguration/protected-blocks/README.md) | Any length-208 coloring within 20 fixed-position disagreements of the known orbit, or with two blocks each having at most one exception | Colorings satisfying both necessary conditions; no unrestricted exclusion of 208 |
| [Small difference-set rigidity](difference-rigidity/README.md) | Classifies nine-point two-color difference sets and ten same-color points under a three-color difference condition; any three-color 31-point difference configuration has diameter divisible by three | Numerical improvements to WS(5) do not follow from this alone |
| [Three-colored positive differences](three-color-differences/README.md) | No set of 31 distinct integers has all positive differences partitionable into three weakly sum-free colors, regardless of diameter | Sharpness at 30 and an improvement to unrestricted WS(5) do not follow from this theorem |
| [Diameter-limited three-color difference sets](three-color-differences/diameter-643/README.md) | No 30-point set of diameter at most 643 has all positive differences in three weakly sum-free colors | Larger diameters, sharpness at 29, or an unconditional improvement to WS(5) |
| [Two exceptional difference pairs](difference-exceptions/README.md) | Eleven points with at most two pairs outside two fresh weakly sum-free palettes. Exactly 14 marked types on ten points with two exceptions; only one is possible for three differently colored shifts. | Three or more exceptional pairs or a better unconditional bound for WS(5). |
| [Three shifts and at most two matching edges](difference-exceptions/matching-two/README.md) | Any third shape of ten starts with no three disjoint old-color edges | Different shapes with three or more disjoint old-color edges |
| [Matching-three exclusion](difference-exceptions/matching-three-643/README.md) | A maximum matching of exactly three old edges for ten common starts of three shifts in intervals of length at most 643 | Outside the two known shapes, configurations with matching size at least four |

The closed component has 7,291,238,011,864 labeled colorings and diameter 52. It is not a count or classification of all length-207 colorings. A satisfying model of a partial endpoint formula is not a coloring of `[N]`; a search timeout is not a refutation.

## Prior work and reproduction

- The published lower bound 207 comes from the [Rowley construction](https://leapsinbounds.org/constants/weak-schur-5/) and [Vicenzi et al., arXiv:2611.22032](https://arxiv.org/abs/2611.22032).
- The earlier [Masbatin/Claude upper bound 650](https://github.com/daniel-munro/leaps-in-bounds/blob/main/certificates/weak-schur/weak-schur-5-upper-650.yml) has a Lean certificate. The [elementary 649 argument](upper-bound/note.pdf), [endpoint 647 argument](upper-bound/computational.md), and [recursive proof](upper-bound/recursive.pdf) give a progression of unconditional bounds, not matching constructions.
- The restricted 196 witness was constructed by [Eliahou et al. (2012)](https://doi.org/10.1016/j.camwa.2011.11.006). The current restricted theorem drops the need to prescribe their fifth color class.
- Each result page links to its proof, checked input, and replay commands. No discovery solver is required to replay the archived certificates.
