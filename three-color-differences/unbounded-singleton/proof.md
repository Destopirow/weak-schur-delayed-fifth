# The singleton branch without a diameter bound

Scope: a hypothetical 30-point positive-difference set with three weak
colours, as defined in the [diameter-limited result](../diameter-643/README.md). At each endpoint split the distances
into two groups of ten and one of nine. Consider the branch where the ten
groups at both ends all split into doubling pairs, and at one end the
nine-group splits into four doubling pairs and a singleton. Reflect to
put that end on the left. The following reductions have no upper bound
on the diameter. They do not treat the other packet branches.

## Geometry

Normalize the endpoints to 0 and 1. Put in a left edge if two positions
are paired with distances t,2t from 0, and a right edge for the analogous
pair viewed from 1. Mark the left-unpaired endpoints 0 and an unknown
singleton, and the right-unpaired endpoints 1 and the points in the
remaining Q packet, NOT splitting off any pairs internal to Q. The
nine-group reduction of that earlier result allows exactly these Q forms:

* one singleton;
* a positive scale of one of the 1892 lists of length 5, 7 or 9;
* a positive scale of (4,8,10,16,21,32) plus a singleton;
* a translate and positive scale of either nine-point two-colour pure
  difference shape of the [nine-point two-colour classification](../../difference-rigidity/README.md), with all nine points monochromatic and
  all their positive differences in the other two colours.

On the right, a packet distance q corresponds to the actual site 1-q.
The graph of pairs is a multigraph whose components are alternating
paths (possibly isolated vertices) and even cycles. A path connects
two unpaired marks, allowing two opposite marks at an isolated vertex.
Orient left and right edges by doubling the corresponding distance from
that side. Thus x maps to 2x or to 2x-1. The only possible vertex of
outdegree two is 1/2, and if both arrows exist its component is exactly
the path (0,1/2,1). In particular every cycle is a directed alternating
cycle. Two successive iterates of the doubling maps around such a cycle
are either x -> 4x-1 or x -> 4x-2. The only periodic points of these
two affine maps are their fixed points 1/3 or 2/3. The only possible
cycle is therefore the double edge on that pair.

Any path connecting two right marks has odd length, starts and ends with
a left edge, and has a unique sink: no point can have two outgoing edges
and the total outdegree is its number of vertices minus one. Reflect to
the coordinate of the distances r,t from 1. From either end, a directed
segment of length a towards the sink begins by x -> 2x-1 and alternates
with x -> 2x. At its end the value is 2^a x-A(a), with
A(a)=floor(2^(a+1)/3), also valid for a=0. Thus

    2^a r - 2^b t = A(a)-A(b),       a+b odd.

The right side is nonzero. If q=|Q|, there are (57-q)/2 edges altogether.

## Singletons on both sides

At least one extreme endpoint is matched, since 28 vertices cannot be
covered by cycles alone. When exactly one is matched, reflect to put
that endpoint at 1. The point 0 is isolated. The remaining path ends at
1 and the other singleton, with a possible separate double-edge cycle;
the entire directed path is recovered from 1 by inverse alternating
steps starting at x -> x/2. When both endpoints are matched, their
component is (0,1/2,1). There is just one more path and possibly the
double-edge cycle. Its sink t lies in (0,1). Generate its incoming
arms by alternating inverse steps x/2,(1+x)/2, respectively starting
with one of these. Swap the arms by reflection to retain only the longer
first. These are 29 affine families in one variable, including the
two constant families.

A subset of 17 positions without a nontrivial three-term progression
is impossible: the complete graph on it, coloured by the positive
differences, has a monochromatic triangle. Indeed one vertex has six
same-colour neighbours; an edge of that colour among the six already
suffices, and otherwise the elementary two-colour six-vertex triangle
bound applies. The only way a monochromatic triangle could be legal
is if its three positions were in arithmetic progression.

The corresponding check is included in the [replay script](replay.sh).

Choose 17 positions avoiding progressions that hold as affine identities.
Except at the roots t of progression equations among these 17 positions,
this finishes the entire family. Skip roots outside (0,1) and coincidences
of required distinct points. The 5427 remaining instances all admit
17 progression-free positions. This is checked directly, including a
hardcoded 17-point witness in the sole greedy miss.

## One scaled Q packet

If max Q=1, normalization already determines its scale. Otherwise the
packet does not contain 0. If 1 is matched on the left, the midpoint
covers both endpoints, so of q right packet marks at most one can be
paired by a path to the remaining left singleton. If 1 is unmatched,
itself the left singleton, it is isolated; now at most one of q packet
marks can be paired by a path with 0. At least (q-1)/2 paths therefore
connect packet marks to one another. One has length at most
floor((57-q)/(q-1)). For r=u k and t=u l in the displayed identity,
the scale u is determined by one such short path.

The corresponding check is included in the [replay script](replay.sh).

Enumerate all the indicated rational scales (156492). Insert all marked
vertices except the free singleton. Repeatedly take an uncovered side
of a selected vertex; choose either a partner at twice or half its
distance (when in range) or use the free singleton once on its proper
side. Stop when every vertex has both sides accounted for. The remaining
unselected components can only be cycles: a path would require two
unplaced marks, but there was only one. Include the double-edge cycle
when possible. Scaling the rational coordinates by three times the
common denominator times 2^30 permits all inverse doubling steps along
a path of at most 29 edges, and the thirds. The 139 complete covers all
fail the 17-point test. Search order and skipping already covered sides
do not restrict any actual completion.

## Six points plus one more singleton

The six ray positions face at most four other marks (0,1 and the two
singletons); at least one path connects two of the six. Its length is
at most 25. This determines the scale by the same formula.

The corresponding check is included in the [replay script](replay.sh).

Use one free mark per side. An unselected path could remain only if
both marks remain unused, with a nonempty odd number of positions still
to add. The program prints every such terminal state with prefix P;
none occurs. All 586 scale candidates are checked and all four complete
covers fail the 17-point test.

## The translated nine-point case

Right distances are u+vT with v>0, u>0, T either [0,8] or the second
list of the [nine-point two-colour classification](../../difference-rigidity/README.md). The total edge budget is 24. When max Q<1, there are
at least four internal packet paths as before; the shortest has odd
length at most 5. Each internal path gives one equation in u,v with
nonzero constant term. Normalize the three coefficients by their gcd
and use a>b by swapping endpoints. Among the 5616 possible equations
of lengths through 23 there is no identical normalized equation
belonging to four disjoint pairs: the independent verifier checks this by matching.
Thus some other internal path supplies a linearly independent equation
(inconsistent rows cannot occur); its length plus the shortest length
is at most 22 since the two other paths use at least one edge each.

When max Q=1, 0 is isolated. If four pairs of packet marks are joined
internally, the same argument supplies a row independent of max Q=1.
Otherwise the remaining right endpoint 1 must have a path to a packet
mark of distance other than 1. To see this, note that 0 consumed one
packet mark, leaving eight of them, 1 and the left singleton. If the
last two are joined to one another, including by an isolated position,
the eight are paired internally. Hence if there are not four pairs it
suffices to join 1, right-distance zero, to another packet mark. The
resulting relation fixes its right distance independently of max Q=1;
the path is of length at most 23. In all cases two crossing equations
determine u,v exactly. This gives the following reproduction:

The corresponding check is included in the [replay script](replay.sh).

After the rational computation, form all possible matchings by
onering.cc exactly as for a single ray. For any 17-point-test survivors,
the common right Q label can be named 0, the colours of the pure
differences fixed by the nine-point classification. On the right the remaining twenty
distances must be split into doubling pairs. The smallest unused
distance must pair upwards, so this pairing is unique. Exactly five
pairs take label 1; the others take 2. Try every such choice and
propagate (and if necessary branch) the weak-sum constraints on the
whole difference set. No conditions outside the difference set are
used. An independent weak-sum hypergraph verifier rules out all 1,037 residual records.
