# Three-colour difference sets, diameter at most 643

Claim (computational): if X is a finite integer set of diameter <=643 and D(X)
is coloured with three weakly sum-free colours (no conditions outside
D(X)), then |X|<=29. This does not lower a numerical upper bound on
WS(5) by itself. This file gives the reductions and algorithm. Run all seven modes and
check the generated logs before relying on the conclusion.

## Endpoint packets

By restriction it suffices to rule out 30 points. Translate its minimum
to 0, and divide by the gcd of the distances; the maximum M lies in
[29,643]. All distances are coloured from the original colouring after
rescaling; positive sums are preserved. From either endpoint, there are
two groups of 10 distances and one of 9, since the one-left-anchor bound
on any colour neighbourhood is 10 (THIRTY.md); use reflection on the
right. Each group of ten splits into doubling pairs {t,2t} or is a scale
of E1 or E2 (THIRTY.md). Each exceptional group is referred to as an E
packet. The group of nine splits into doubling pairs and one residual
Q packet of size 1,5,7 or 9, of one of the forms below.

For the nine-point reduction run the corrected one-anchor generator with
n=9, no restriction on the first source of a doubled edge, and no final
perfect-matching shortcut. The proof of its other pruning rules is
unchanged. Reproduce from ws5-study with:

    g++ -O3 -std=c++17 -ftrapv src/nearten.cc -o out/nearten
    out/nearten >logs/nearten
    python -B src/nearpack.py >logs/nearpack
    python -B src/makerays.py

The ranks printed by nearten are not used. Each of the 192817 surviving
edge-colour words is processed as follows. Write 0 old for the common
colour on the nine elements and 1,2 fresh. An old edge from y to z with
y<z forces z=2y. Its graph is a union of directed paths. Greedily match
each first unmatched vertex to its old successor, if there is one; if
this leaves exactly one unmatched point then no further information is needed. Otherwise
impose every monochromatic triangle equation on the ordered nine
positive gaps including the gap from 0. Integer elimination gives all
gap expressions in free variables up to a common positive factor.
An equation with nonzero weakly one-signed coefficients is impossible;
so is an expression forcing a gap nonpositive. Identically equal
distances cannot bear distinct labels. If a same-colour sum of two
formal distance expressions equals a third of that colour, then in
any actual realization the two addends must coincide. Adjoin this
equation (strict rank increase if they are formally different) and
repeat. A common factor normalization is performed using exact
integer gcds. The loop of at most nine steps is enough: each new
independent equation lowers the dimension, and any dimension-zero
case contradicts positive gaps. Even early stopping would leave a
valid outer approximation if only forced equations had been used.

Group positions into rays by their primitive coefficient vectors.
The vector of any actual positive position is nonzero. On each ray
the positions are proportional to the gcds of their coefficients;
divide the integer list by its common gcd, hence the scale on an
integer realization is a positive integer. Matched positions always
lie on the same ray, by the monochromatic triangle through zero.
Discard all rays fully covered by the greedy matching, retaining
their points as ordinary doubling pairs. The remaining rays give:

* 149810 words reduced immediately to an arbitrary singleton;
* 19776 words discarded by the algebraic tests;
* 1182, 9548 and 12497 words respectively retaining a single ray
  on 5,7,9 positions. These give 8,178,1706 distinct primitive
  lists, in out/pack-rays;
* two words retaining a singleton and a scale of {4,8,10,16,21,32};
  allow them to vary independently, with seven distinct positions;
* two words retaining nine singleton rays. There are no old edges
  (such an edge would force two positions onto a common ray).
  NINE.md applies to the two-colour differences, so allow all
  positive translates of the two nine-point shapes there, with
  any positive integral scale (both have gcd of gaps 1).

All forms are supersets of the actual realizations. The ray list
SHA-256 is 19969b3aaa890725b565dca2a5d00660acdf74f700cc2f628cc35078a93c8e55.

## Joint cover algorithm

A left packet S occupies precisely S; a right packet S occupies
M-S. On each side independently, mark its own endpoint covered,
choose 0,1,2 disjoint E packets, one Q packet, and disjoint
doubling pairs to cover all other selected points. The total number
of selected points is 30. Every selected point must be covered on
both sides. No relation between colours at the two endpoints is
assumed. Reflect so that the number of E packets on the left is at
least the number on the right. If neither endpoint uses any E,
reflect if necessary so the left Q is nonsingleton unless both Q
are singletons. The latter case is separate. Reproduce by:

    g++ -std=c++17 -O3 -ftrapv src/q30full.cc -o out/q30correct
    for k in -1 0 10 11 20 21 22; do
      out/q30correct 29 643 $k x > logs/force2-$k 2> logs/force2-$k.sum
    done

Each run requires exactly one .sum record per M, in increasing order:
M, packet count, DFS visits, right-assignments during DFS, completed
covers, primitive completed covers, reserved field, surviving endpoint
colourings (counts covers having any survivor), CPU seconds. No SAT
solver is used. Any survivor is emitted on stdout when an extra fourth
argument is supplied.

Generate all E choices first. Let U be the current selected set; if a
point x still needs coverage on side s with distance k from its own
endpoint, the possible partners have distances 2k or k/2 when in range,
integral, and not already marked on that side. If none exist, that
side's remaining Q must cover x. If H uncovered points lack any such
partner *already in U*, each needs a distinct new point or must lie in Q.
Thus |U|+H<=39 before choosing Q. For any proposed Q, those |Q|-|Q∩U|
new points of Q cannot be the partner of any of these H points;
at least H-|Q∩U| further new sites are required. Hence
|U|+H+|Q|-2|Q∩U|<=30. These bounds explain holes() and checkE().

Q packets are joined using a necessary additive invariant. On integers
modulo M, choose values f(x) in an abelian group such that
f(2x)=-f(x). The code uses the direct product of the additive group of
64-bit integers modulo 2^64 and the bitwise-XOR group. On each cycle
of the doubling map choose a signed element alternating by parity if
the cycle has even length; if odd, use an element of order dividing 2.
Extend backwards along in-trees. Every value is checked explicitly
against the relation. A left or right doubling pair has total f weight
zero, since its sites satisfy y=2x modulo M in either orientation.
Summing f over the selected positions, the packets on both sides must
have identical weights, since f(0)=f(M). Hash collisions only weaken
this filter. Also sum the distances, now modulo 3: each doubling pair
and E has sum divisible by 3, while the sums on the two sides add
to 30M. Thus sum(Q_left)=-sum(Q_right) modulo 3. The complementary
right packets are indexed by these three invariants.

At each DFS node there is a finite union of selected sites, with two
independent partial covers. Pick the still-uncovered site/side with
fewest nominal options. Try every permitted pair and, if not yet
placed, every permitted right Q containing the site. If the partial
set is completely covered on both sides before the right Q has been
placed, add every possible disjoint right Q. Once fully covered,
all remaining positions would have to be covered by doubling pairs
on *both* sides in a component disjoint from the existing points.
Only the pair {M/3,2M/3} is possible. Indeed away from M/2 the
far-endpoint partner is forced by the map F of THIRTY.md; no such
point maps to M/2, and the only nonempty finite closed set off the
centre is the two-cycle, by injectivity and contraction. The centre
itself cannot then be covered since its partners would have to be
0, M, M/4 or 3M/4. Thus only two missing positions can be added,
and only when both cycle points are integral and absent. Finally
discard nonprimitive X, already represented at smaller diameter.

## Colour rejection

src/qew.inc is included by q30full.cc. For each full geometric cover,
reconstruct the endpoint pairs greedily on the remaining unmarked
distances (a perfect matching on finite doubling paths is unique).
Merge distance variables equated by packet membership and doubling
pairs, on both sides, by a disjoint-set forest. Count occurrences of
each resulting class on each side. The left Q has colour 0; try the right Q with colour 0 and with
colour 1 (rename its label if different). Equal roots only permit
the same colour; **different roots allow both choices**. No other
colour symmetry is used in the final check. Test the colour counts 9 for the Q
colour and 10 for the others, per side. All distinct-addend relations
on endpoint distances must hold. At each complete endpoint assignment
propagate to D(X) by the following rule. Whenever two distinct forced
distances x,y share colour c, remove c at x+y if present and at
|x-y| if present and not equal to x or y. A domain of one colour
becomes forced; a domain of zero colours rejects the branch. This is
one-way propagation only; no assertion is made that its survival
would prove existence.


## Results, 2026-12-13 17:11 UTC

The program header in q30full.cc is a stale comment inherited from the
no-E pilot: the implementation handles all E modes specified above.
Use only the corrected qew.inc with SHA-256
b84abffc347db78118821deb71383268db45479dc4266a45f83fe61c1bff7d8f.
The old logs q30all-*, q30force and q30paint must not be used.
The command python -B src/q30summary.py verifies coverage of the
corrected logs and yields, in order (mode, nodes, covers, primitive
covers, survivors):

-1	841842	0	0	0
0	977928020	1097665	965888	0
10	2338925387	9717	6610	0
11	101558943	2570	2039	0
20	6213548	32	27	0
21	1259488	13	9	0
22	16	2	2	0
all	3426727244	1109999	974575	0

The mode -1 means both Q singleton and no E; 0 means no E and a
nonsingleton left Q. Other modes denote the left and right E counts.
The DFS visits includes intermediate candidate extensions even when
the unassigned remaining positions cannot be filled.

In a five-colouring of N<=643, for any translated two-anchor pattern
with distinct assigned colours and m starts, join two starts when
their positive difference has an assigned colour. Every vertex has
at most one later neighbour in this graph (the crossing identity),
so it is a forest. Removing any vertex cover leaves a set satisfying
the three-colour difference hypothesis, hence of size at most 29.
The graph has a matching of size at least m-29 by the bipartite
matching theorem, or by the standard leaf-neighbour induction for
forests. In particular saturation m=32 requires three disjoint old
pairs. This alone does not reduce the numerical upper bound on WS(5).
