# One, two or three doubling chains in a ten-packet

Hypothesis: X is a set of 29 integers, minimum zero, with only the positive
differences required to be weakly three-coloured. At the origin either the
packet sizes are 10,10,8 or 10,9,9 by the one-anchor bound. A ten-packet A
can be exceptional E1/E2 or matched (THIRTY.md). Here we prove that in the
matched case the graph of all dyads on A has **at least four components**.
This is an intermediate result. The one-E and four/five-component cases
are not excluded here, and no claim of a global 28 follows.

## Catalogue

Use the 2740 candidate rows in logs/tenfull (build as in CROSS.md).
The positive part of the edge word records the 45 colours internally on
A, with label 0 the packet colour. If a monochromatic triangle occurs
in that part, matchpack.classify imposes the equal-adjacent-gap equations,
using exact unbounded integers throughout. It eliminates all its linear
equations on the ten positive gaps by first nonzero pivots; a nonzero row
of one weak sign is rejected. Recover positions in free coordinates up
to a common positive multiplier. A gap with no positive coefficient is
impossible, identically equal distances must agree in label, and whenever
two different distance forms of one label sum formally to another of
that label, the two summands are necessarily equal. Impose the new equality
and repeat, asserting strict rank increase. This rejects 903 words; the
only two other words with such a triangle have the single proportional
class E1 or E2. Neither is matched. On all remaining 1835 words follow each
0-edge into the doubled point: each path has even order. Permute paths of
equal order and swap the two other labels to choose the canonical 45-digit
word. Paths are listed in order of length, internally in increasing order.
There are 54 types (out/ten-types, zero-based): index 0 for five paths,
1 for four, 2..9 for three, 10..30 for two, and 31..53 for one.

    python -B src/matchtypes.py >logs/matchtypes
    python -B src/contactword.py >logs/contactword

## Clean outside points

For z in X outside {0} union A, call z clean if no monochromatic triangle
uses z and two members of A. Its column of ten colours on distances into
A necessarily avoids assigning the same label c to both endpoints of
an internal edge of label c. Enumerate these columns by testing all 3^10
words. If y and z are clean, then for c the colour of their edge, every
site where their two columns both have label c forms a monochromatic
triangle with y,z. These sites can only be the three progression completions
2y-z, (y+z)/2, 2z-y, which themselves form a progression. Thus discard
column pairs with at least four common c sites, or three on the same
power-of-two path. Pairs of identical columns are also tested.

For two or more paths, contactword.py verifies that either no edge label
is possible, or one label is possible and there is a fixed common witness
position in all surviving column pairs for that label, or two labels are
possible and each has two fixed common positions. In the one-label case
the clean points and the common witness would have entirely monochromatic
differences, hence at most three points (four such points would force
three consecutive equal gaps and the forbidden 1+2=3 on that scale).
In the two-label case, normalize the two fixed witnesses for one label
to 0,1. The only possible pairs y,z with both witnesses completing their
progression are (-1/3,1/3), (1/3,2/3), (2/3,4/3). Thus these edges lie on
the ascending four-vertex path, for each colour. A complete graph on four
clean points cannot be covered by two ascending paths: both would have to
use all four sites and all three consecutive edges, which coincide. Hence
there are **at most three clean points**. For four and five paths there is
not even a single clean column.

For one path, normalize A=6*(1,2,4,...,512). Let U consist of the positive
values outside A obtained as x+t(y-x) for x<y in A and
t=-1,-1/3,1/3,1/2,2/3,4/3,2. All outside points not in U are clean. A pair
of them cannot have two common c sites at its edge label c, since then
the two fixed witness calculation above would put both in U. For each
one-path type the column test gives at most one label that ever has
fewer than two common sites. Thus at most three outside U occur. For each
candidate inside U check colourability of its joint differences with A
and zero, and for each surviving pair repeat with both candidates. Use
the given colours on D(A union {0}), and forbid label 0 at new positive
sites since the packet is already full. Check all distinct-addend sums
by finite branching and unit propagation. The simple graph of possible
pairs has clique number at most 13 over all 23 types, so |X|<=11+13+3=27.

    python -B src/tenchain.py >logs/tenchain

## The AP witness graph

With two or three paths at least 15 of the 18 additional sites must have
a monochromatic triangle into A. Parameterize the paths by positive scales
t_j; the vertices on path j are (2,4,8,...) times t_j. For every pair x,y
of A there are three candidate sites z: the midpoint and the two exterior
continuations. Number these in packet index order then the indicated order
(three slots per index pair, 135 in all). Such a **witness** requires that
both distances from z to x,y have the colour of |x-y|. A set of 15 faulty
sites requires a 15-clique of pairwise compatible witnesses at distinct
positions, choosing a single witness per actual site.

packetrank.check tests one or two witnesses. Take all distances on these
sites, A and 0, keep the prescribed labels and forbid label 0 at the new
sites. Propagate the distinct-addend constraints and branch as needed.
The generic test represents linear forms in the positive scales by signed
radix expressions at t_j=100000^j up to sign. This number substitution
is only a key for **formal** linear forms. Coefficients at any initial
site have absolute value <=1024, at a continuation <=3072, at a distance
<=6144 and at a signed sum/difference of two distances <=12288, strictly
below half the radix. There are no accidental formal collisions. A signed
relation between three lengths persists as a weak triple under every
specialization in which all three absolute lengths remain distinct and
nonzero: one must equal the sum of the other two. Nonzero is automatic
for distinct sites. For every triple used in a propagation or conflict,
collect all nontrivial equations making any two lengths equal up to sign.
Drop only nonzero equations with coefficients of one weak sign and
normalize by the gcd. Outside the union of the recorded hyperplanes an
actual colouring specializes backwards to a solution of the tested
constraints even if two forms agree for another reason. Constant
conflicts, including an identically repeated vertex or disagreeing labels
on identical forms, remain impossible everywhere.

Let U be the generic one-witness survivors, F the generic pair graph on
U. For each equation h let R_h be the rejected vertices with that possible
exception and E_h the rejected pairs in U with that exception. For a
scale tuple satisfying the equations I, the true clique number is at most

    omega(F union the E_h for h in I) + |union of the R_h for h in I|.

This is only an upper estimate; it places no constraints on the newly
recovered vertices. Generic clique numbers are below 15. For two paths
one equation already determines the ratio exactly. For every positive
ratio whose estimate reaches 15, recompute the exact witness and pair
tests at that scale, omitting witnesses ruled out by the estimate. All
resulting clique upper bounds are below 15 (logs/packetpairs, where
a single-site survivor count below 15 may replace its clique size).

    python -B src/packetpairs.py >logs/packetpairs
    python -B src/reportpacket.py >logs/reportpacket

## Three paths

For the root data in out/surplus-{2..9}.json and .in, reportpacket.py
uses the preceding computation without a numeric ratio test. If at least
two independent recorded equations hold, the positive scale ray is a
normalized cross product. packet3.cc enumerates every such pair and sorts
all (ray,incident row) records. Every active equation is present at the
ray because it has an independent partner there. Add all its E edges
and possible recovered vertices. Test the upper bound above, and discard
repeated A vertices, contradictory labels, or already forbidden triples
in the prescribed palette. Output every remaining ray with its overestimate
of possible witnesses.

If only one plane h holds, it must have estimate >=15, which is precisely
the hard flag in the input. packetline.py eliminates the largest coefficient
of that row, keeping the two other positive ray scales free. Multiply
through by its absolute value to avoid denominators. Use radix 10^8 on
the resulting two-dimensional coordinates; the original absolute row
coefficients are <=160, so even 12288*3*160 is below half this radix.
If a formal prescribed triple fails, record its possible coincidences.
Otherwise retest the recovered vertices and, as needed, the original
vertices and pairs on that plane. Even if the secondary test would
permit a pair absent from F union E_h it is not needed, since h is the
only original plane active in this branch. Any newly used exceptional
equation in the two coordinates fixes a numerical ray; keep the entire
original candidate set U union R_h for that test. There is no OPEN line
in logs/packetline. Repeated numerical rays receive unions, not
intersections, of the candidate lists.

Finally packetcheck.cc checks every numerical ray. Static assigned
differences eliminate colours at new sites by all sums and differences
of like-coloured pairs except degenerate triples. The remaining binary
and ternary constraints are checked by propagation/branching for one
or two witnesses. Both clique recursions use only elementary pruning:
a greedy proper colouring needs at least as many classes as any clique,
and branching deals with cliques containing the chosen point then those
avoiding it. In all 16 runs the fourth field (survivors) is zero.

    flags='-std=c++17 -O3 -march=native -fsanitize=signed-integer-overflow -fno-sanitize-recover=all'
    g++ $flags src/packet3.cc -o out/packet3
    g++ $flags src/packetcheck.cc -o out/packetcheck
    python -B src/packetline.py >logs/packetline
    for i in {2..9}; do
      out/packet3 <out/surplus-$i.in >out/rank3-$i.lst
      for p in rank3 line3; do
        out/packetcheck out/surplus-$i.in 15 <out/$p-$i.lst >out/$p-$i.res
      done
    done

See logs/{packet3,packetcheck,checkline3}, and the corresponding empty .res
files. No reliance on solver timeouts or bounding the diameter.
