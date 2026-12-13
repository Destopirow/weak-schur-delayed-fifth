# The nonsingleton branches, with no diameter bound

This note is about an arbitrary finite set of positive differences
weakly coloured in three colours, not about WS(3) or the conventional
3-colour Schur problem. It complements UNBOUNDED.md, which deals
with at least one singleton Q. Use the ten- and nine-packet reductions
of THIRTY.md and TWENTYNINE.md, and the normalizations of UNBOUNDED.md.
The no-E restriction follows from CROSS.md. Check the final status of
all programs in STATUS.md before claiming a result.

We suppose |X|=30, min X=0 and max X=1, scaling rationally. Each
endpoint has two monochromatic groups of ten, each partitioned into
five disjoint doubling pairs. Its remaining nine distances split into
doubling pairs and either a singleton (already treated), or

* R: a scale of one of the 1892 rays of sizes 5,7,9 (out/pack-rays),
* S: a scale of the six marks (4,8,10,16,21,32), plus one free mark,
* T: a positive translate and scale of one of the templates T0=[0,8]
  or T1=(0,6,8,10,11,12,14,16,22). These last are pure: their
  differences have only the other two colours, as in NINE.md.

A mark on the left is the site x=r with prescribed distance r from
zero and no left partner. On the right it is the site x=1-r with
no right partner. Include also the marks of distance zero at their
own endpoints. Each site has one edge of each unmarked side. The
edges per side are disjoint pairs at distances d and 2d. With n,m
nonzero marks (including free marks), the number of edges is exactly
B=29-(n+m)/2. All cuts below are necessary conditions only.

## 1. The path arrangement

See UNBOUNDED.md for the elementary directed path argument. The cycle
on the thirds is the only possible cycle. When neither endpoint is a
nonzero mark of the other side, the two endpoints are paired with the
midpoint, so remove their three-site path, deduct two edges from B, and
omit their two zero marks. This is mode 0. In all other cases remove
no edges and include the two zero marks. There is no outdegree-two
vertex now. Each component other than the optional cycle is an
alternating path between marks (a zero-edge path is allowed) with
one sink. Moving from either mark toward that sink, in distance
coordinates from its own side the walk is uniquely given by

    r -> 2r-1 -> 2(2r-1) -> ...,
    r(a) = 2^a r - A(a),    A(a)=floor(2^(a+1)/3).

The edge from the mark is of the opposite side. Link a pair of marks
of distances r,t with arm lengths a,b to a common sink. Necessarily:

    same side:  2^a r - 2^b t = A(a)-A(b),        a+b odd,
    opposite:   2^a r + 2^b t = 1+A(a)+A(b),      a+b even.

These formulas also apply to a zero mark with its arm of length zero.
Both arms stay in [0,1]. An arm of positive length can start only
at distance >=1/2. Therefore at least one of each pair of linked
marks has distance >=1/2; for a zero-length link this follows
from r+t=1. A ray k*u with largest coefficient K has u<=1/K,
so at most #{k: 2k>=K} marks can be this high. Count each free mark
as potentially high.

The site set is recovered without having to reconstruct the paths
as chosen. Once scales and translates are fixed, mark all mandatory
sites and endpoints. The visit() routine from twofree.cc repeatedly
chooses a pending site/side with least branching and tries both
possible partners in range (double or half the distance on that
side), as well as using a pending free mark on the appropriate side
when available. Do not overlap two chosen coverings on the same
side. While inserting a partner, never exceed 30 sites. Once all
pending sides are covered, additional components need two remaining
marks if they are paths, or can only be the possible cycle on the
thirds. The program emits a P record if an entirely new path with
two free marks could still be needed. No such record occurs. This
procedure is exact with denominator 3*W*2^30 if the prescribed sites
have denominator W: inverse doubling along a path of at most 29 edges
is exact on that grid. No primitive-diameter cut is made. A cover
with an explicitly found 17-point progression-free subset is impossible
as in UNBOUNDED.md. All other completed geometries are emitted for
further checking.

## 2. Two ray-type packets (R or S)

For two ordinary rays use tworays.cc. By reflection take the left
ray index not less than the right. Each pair equation in section 1
is a line a*u+b*v=c on the two scales. An arm of length h is omitted
if even its largest possible starting distance has 2^h r < A(h);
then that step is impossible. A same-side equation can be reduced
to p*u=q with q>0 by signing it (the two lengths have different
parities), and requires p>=K*q. In mode 0 select a positive mark,
try all admissible links from it, and impose this first equation. In
the other mode at least one ray reaches 1, so use either of these
equations as the first (consume no links). Given one equation, choose
a remaining positive mark whose own coordinate is not fixed by the
equation. Try all disjoint links starting there within the remaining
edge budget. An independent second row gives one point by integer
determinants. Inconsistent parallel rows are discarded. For coincident
lines, consume the actual two marks and the used length and continue
seeking an independent equation. A failure to find such a mark
would abort the program; no such terminal case is encountered.
The resulting positive scale points must fit in the unit interval,
with neither maximum equal to one in mode 0. Check ends of the
selected arms. Identical pairs of scales are deduplicated.

As a prefilter, list each marked site's possible directed walk
towards its sink up to the edge budget. Join two marks provisionally
if two walks can meet with the right parity and total length. A
perfect matching in this graph is necessary and is tested by fully
branching on the first unmatched mark. All survivors go through the
cover search of section 1.

For S on at least one side use sixrays.cc (the six-point record is
appended last; order still chosen by reflection). The two zero
marks are included outside mode 0; no endpoint saturation equation
is assumed, since a free mark can coincide with the opposite endpoint.
At each selected positive mark in both stages of the line search,
also allow it to be linked to a free mark, if still available, by
deleting it and one free allowance and leaving the length budget
unchanged. The matching prefilter allows as many unmatched vertices
as the total number of free marks. Mark placement in the subsequent
cover search is still on the required side. The overlap/assignment
relaxations are all made in the overcounting direction.

    g++ -O3 -std=c++17 -ftrapv src/tworays.cc -o out/tworays
    out/tworays <out/pack-rays >out/tworays-left 2>logs/tworays
    g++ -O3 -std=c++17 -ftrapv src/sixrays.cc -o out/sixrays
    out/sixrays <out/pack-rays >out/sixrays-left 2>logs/sixrays

An unused renamed main from twofree.cc can give a compiler warning.
The two last log records have respectively 329116 and 836 modes after
the potential-height cut, 136229749 and 974933 distinct scale points
(counted per pair and mode), 366 and 8 through the matching cut, 3604
and 2148 cover-search calls, 0 and 6 full covers. All six covers are
excluded by the 17-point test. Both output files are empty.

## 3. One T packet and a ray-type packet

Put the T packet on the left at distances t+s*T, and the right ray
at z*R. There are three unknowns. Use translate_fast.cc, not the
experimental pilot copies. Again impose one link at a time from a
chosen mark and permit skipping one mark against the free mark only
for type S. In nonzero mode with type R take one of the two saturation
equations as the first equation. For two chosen rows p.u=a and q.u=b,
use n=p cross q and m=b*p-a*q. Dependent compatible rows can again
be consumed. For a third row h.u=c the unique solution, if nonsingular,
is

    u = (n*c + h cross m)/(n.h).

Otherwise consume the dependent row if the numerator vanishes. On
a line of two independent rows, the code parametizes the solution by
one variable in [0,1] using the same two-by-two minors. Intersect
the interval with necessary conditions: positivity (or its closure),
both maxima <=1, enough high left marks to meet the bound of section
1 after crediting all possible right high marks and the free mark,
and feasibility of both arm ends. All comparisons are integer cross
products. At a singleton interval require strict positivity and, in
mode 0, strict upper bounds on the maxima. The chosen next mark has
coordinate expression independent of the already imposed rows. The
end-of-branch case in which no such site is available needs care;
it is not discarded (see below).

In the nonsingular case apply the matching test to the remaining
marks only, with the unused edge budget and remaining free allowance.
For the case of no free mark, apply a further mod-3 cut. With common
denominator W, multiply all distances by W*2^30 and first omit the
possible detached cycle. All remaining positions now have integral
distances, since they are on paths starting at prescribed marks.
Every matched pair has sum zero modulo three. Thus the sum of all
prescribed distances is congruent to 30*W*2^30 or 28*W*2^30 modulo
three according as the cycle is absent or present. Removing 2^30
leaves the residues 0 or W. The cover test from section 1 and the
finite colour check from section 5 finish these branches.

If no mark with coordinate varying along the line is left, and all
marks have been consumed without free marks, a remaining budget >2
is impossible. All other terminal lines are printed (after exact
deduplication). There are exactly two LINE records. Both are in mode
0, all marks consumed, no free mark, budget exhausted. For j=0,1
write H=max Tj. The other ray is H+Tj with scale z. Their coordinates
are

    4t=3-2H*z,    4s=z.

The two emitted lines account for entire path families, not just the
point solutions used for testing. No same-side link of right marks
can be a formal identity in z, since the constant term on the left
would be zero while A(a)-A(b) is nonzero. Every link must therefore
cross sides (both have nine marks). A zero-length cross-link cannot
hold identically. With 18 edges available, all nine paths have length
two. Directly checking the arm equations leaves exactly the link of
index i on the left to 8-i on the right with arm lengths (2,0).
The replay computes all 30 affine positions from these arms. This
only describes the dependent case: a nonidentity equation encountered
in the search instead gives a point, already covered. The colour
test is in section 5.

    flags='-O3 -std=c++17 -march=native -fsanitize=signed-integer-overflow -fno-sanitize-recover=all'
    g++ $flags src/translate_fast.cc -o out/translate-hi
    out/translate-hi <out/pack-rays >out/translated-fast-left 2>logs/translated-fast
    python -B src/q9left.py out/translated-fast-left >logs/trhi-replay
    python -B src/familyreplay.py logs/translated-fast >logs/family-ray

The log finishes after 7572 runs (1893*2*2). There are 6949 candidate
triples after the filters, 246659 cover visits and 559 full covers.
The 209 residual finite geometries require 46794 colour-check nodes.
The two line families require 504 left endpoint assignments;
the 21 candidate roots have no survivor.

## 4. Two pure translated packets

Put X marks t+s*Ti on the left and Y marks u+v*Tj on the right,
taking i<=j by reflection. This notation X,Y in sections 4-5 refers
to packet **distances**, not to the entire 30-set. Mode 0 uses the
central path as before. In the other modes, bit 0 indicates a left
packet attaining 1; bit 1 indicates a right packet attaining 1.
Require each indicated equality, put the two zero marks in, and
remove each zero-length link between a packet maximum of distance 1
and the opposite endpoint mark of distance zero. Thus every remaining
path is ordinary. All other packet maxima must be strictly less than
one. Decisions about actual colours are postponed.

For every two distinct remaining marks precompute all path equations
of section 1 with arm sum at most the edge budget, sorted by total
length. Zero marks can have only arm length zero. For a row
p.(t,s,u,v,1)=0 a necessary feasibility test on the closure of the
parameter domain is that the sum of two linear forms can attain -p5.
For example p1*t+p2*s has extrema the least and greatest of
0,p1,p2/max(Ti), since t+s*max(Ti)<=1 and both variables are
nonnegative. The code multiplies these extrema by 88. If two rows
are known, the same feasibility test can be used on any row eliminating
one variable. The selection process traverses disjoint links by
increasing list index. With b edges and h paths remaining, the next
link has length at most floor(b/h). If even the first available list
entry has length b/h exactly, all remaining paths must have that length:
branch on the path incident to the first unpaired mark and do not
advance the starting index. This enforces no arbitrary tie-break
between possible equal-length paths. At a completed pairing either 0
edges remain, or 2 for the possible cycle on thirds.

Use the homogeneous five-entry rows including the constant. Rank
two uses elementary elimination; rank three uses all signed three
by three minors of the first three independent rows. Their Hodge dual
is a skew matrix J with entries J_ij=(-1)^(i+j) times the determinant
deleting columns i,j for i<j. Its image is the two-dimensional
nullspace and its kernel the row space. If its last row vanishes
there is no solution with last coordinate one. Otherwise choose
j with J_5j nonzero. Along the normalized solution line, writing
lambda for the jth unknown, the vector is

    (J[:,j] - lambda*J[:,5])/J_5j .

Intersect the interval lambda in [0,1] with nonnegativity constraints,
both maximum constraints and bounds on every arm end. The bound
checks allow equality at either endpoint, even when that would later
be invalid. For a new equation p independent of these three, J*p
spans the nullspace of all four, and dividing by its last coordinate
gives the only possible scale point. A dependent row is still kept
as a selected link and its arm bounds applied. All computations are
integer, with wide (128-bit) cross products for interval comparisons.

On a point solution, check positivity, the maximum constraints and
bounds on selected arm ends. On the as-yet unpaired marks use the
matching test with the remaining budget. Deduplicate surviving
points per shape pair and mode, then run the whole cover search of
section 1. It is important that the cover search needs to run only
once per point: the previously selected links themselves are not
required by it. Completed pairings of rank less than four are
printed as F records with the shape indices, mode, cycle-edge count,
rank and all selected links (i,j,a,b). The mark numbers 0..8 are
on the left, 9..17 on the right, 18 and 19 at the two zero marks.
Complete finite geometries that pass the first 17-point filter have
numeric records. They too require checking.

### A simple obstruction for the large repeated cases

Suppose mode 0 has nine links across the two sides, all with the same
(a,b) among (0,2),(1,1),(2,0). The nine right packet sites (physical
locations 1-y) are distinct from all left packet sites. They occur
in nine **different** left doubled pairs since they are in different
components. They are all the lower ends of these pairs for b>0, or
all the upper ends for b=0. Indeed when b>0 each first step towards
the sink doubles the distance from the left. When b=0 the last
step from the left mark is a left doubling into the right mark.

On the left these nine sites must take the two nonpacket colours,
each assigned to five left pairs, so at least four sites take each.
One such colour c differs from the common right packet colour d.
No two of the at least four c sites can be doubles: this would
put the partner of one site at another site already in a different
pair, by the **common direction** just proved. Their differences
therefore avoid c by weak sum-freeness; these differences also
avoid d by right packet purity. Four positions cannot have all
their distances of one colour, since then every three of them must
be in arithmetic progression. This excludes all these records
without solving for any parameters. The argument does not require
that arbitrary members of different doubled pairs never be doubles
of one another, which would be false.

## 5. Finite and affine colour checks

Every remaining branch here has a pure left packet of nine. In a
complete finite geometry fix its common label at 0, and the two
fresh colours on its differences as given in NINE.md. The remaining
20 nonzero distances from the left must form ten doubled pairs.
The first remaining distance must pair upward, so there is at most
one such perfect matching. Choose five pairs to take label 1, the
others 2. On the full positive difference set propagate each
monochromatic pair in a weak triple into a deletion at the third
member, branching on non-singleton domains as necessary. This is
q9left.py calling q9right.py after reflection. Check every assertion;
a failed assertion or incomplete run is not a proof.

After the uniform obstruction all remaining F records are required
to have rank three. Reconstruct their linear equations independently
from the arms, including any normalized maxima. Use exact triangular
elimination and one free variable lambda in (0,1); it is an actual
packet shift or scale. Express all sites as affine forms in lambda:
the endpoints and all linked paths, the midpoint in mode 0 and the
thirds if a cycle is needed. Identically coincident sites beyond
the required common sinks and already identified endpoints leave
fewer than 30 distinct positions and are impossible. Also discard
an identically zero nonzero mark, or an empty open interval after
requiring the parameters positive and all formal interior positions
strictly inside (0,1). Verify the left doubled pairing on the formal
positions. This pairing exists in each actual path family: it is
specified by the left edges. For positive distinct positions it
is unique by the same least-remaining argument.

In a one-dimensional family either:

* Select 17 sites with no progression holding as a formal identity
  among them. Check the property directly. Then only the finitely
  many roots in (0,1) of progression equations among these 17 sites
  need inspection, by the elementary Ramsey bound of UNBOUNDED.md.
* Try each of the 252 choices of five left doubled pairs. The
  prescribed colours on every left distance and the pure left
  packet gaps must agree on identical affine lengths. Otherwise
  that choice is impossible. Among the known positive lengths,
  require an explicit identity f+g=h with the same prescribed
  colour and formally different addends. The only possible exception
  is the root f=g. The verifier asserts a contradiction or such an
  identity for every choice; if one were missing this test would
  give no conclusion.

Handle all roots collected by the applicable method. Discard
coincident positions, nonpositive parameters and out-of-range
positions. A concrete progression-free 17-subset if found again
suffices; otherwise apply the full finite colour check. The witness
search in indep30.py can be cut short; only checked witnesses are
used. The two lines of section 3 use only the second method and no
purity or extra labels at the right endpoint.

### Reproduction

    flags='-O3 -std=c++17 -march=native -fsanitize=signed-integer-overflow -fno-sanitize-recover=all'
    g++ $flags src/doublepacket.cc -o out/doublepacket
    out/doublepacket >out/dp-left 2>logs/dp
    python -B src/dpfilter.py out/dp-left out/dp >logs/filterdp
    python -B src/q9left.py out/dp.fixed >logs/q9leftdp
    python -B src/familyreplay.py out/dp.pencil >logs/familydp

Do not disable Python or C++ assertions. The programs use only the
standard library, the stated rays file and local includes/imports.
Each shape pair can also be generated separately with the arguments
0 4, 4 8, or 8 12 to doublepacket, in the order 00,01,11. The
logs/dp counters are cumulative across modes and successive pairs.
The family replay imports families30.py, indep30.py, chain30.py,
q9left.py and q9right.py. It is intentionally stricter and smaller
than the exploratory affine30.py and affinefast.py, which are not
needed for certification.

### Results

The final doublepacket run used 12 modes. It yielded 14886 scale
points through the filters and 4211 complete covers (962534 visits).
Of 893 explicit geometries, all fail in 140303 finite colour-search
nodes. Of 3272359 F records, 3265920 fall under the uniform nine-link
obstruction, and the other 6439 all have rank three. Their exact
reconstruction gives 159 without extra formal coincidences, of which
107 pass positivity. Sixty-five families have a verified generic
progression-free subset of size 17. The other 42 use 10584 left
endpoint colour assignments. There are 45002 roots in the two
tests together, counting separately by family. All 985 still
requiring the finite colour check fail, in 221422 nodes.

The final summary logs are logs/{dp,filterdp,q9leftdp,familydp}.
The original replay material is hashed in out/arrangement.sha256.
After regenerating the material, compare the statistic columns
rather than the seconds column. On a fresh run, wait until the
entire geometry file has closed. The sum of the final cumulative
'bad' and 'lines' columns must equal its line count, here 3273252.

Together with UNBOUNDED.md and CROSS.md this proves the unrestricted
three-colour positive-difference bound |X|<=29 by a finite check.
This last result does not directly improve the WS(5) upper bound.

### Alternative to the two LINE colour tests

For the two specific T/R line families, the right distances are
z*(H+Tj), H=8 or 22. The links (2,0) place their nine physical
sites at distinct high ends of left doubled pairs. As before, at
least four take a common left colour c different from their right
packet colour. Their mutual distances avoid c. They also avoid
the right packet colour, except possibly for the pair of extremes
of the whole ray, since the only doubling in the ray is H,2H.
For any four such positions in order w<x<y<z', all distances
except perhaps z'-w must therefore take the third colour. The
triples w,x,y and x,y,z' force a four-term progression. The
outermost edge cannot also have the third colour (its length is
the sum of one and two steps). It must hence span the whole ray.
But the spacing in ray units would then be H/3, not an integer.
This independently excludes the two line families.
