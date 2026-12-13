# A 29-point upper bound for three weak colours on positive differences

**Abstract.** Let $X$ be a finite set of integers. If the positive
differences of $X$ can be coloured with three colours so that there
are no same-colour distinct $a,b,a+b$, then $|X|\leq29$.
No bound on $\max X-\min X$ is imposed. The proof combines endpoint
rigidity with an exact finite enumeration of alternating paths of
doubling pairs and their one-parameter exceptional families. This
bound is not asserted to be sharp. It is a difference-set statement
arising in the study of the five-colour weak Schur number; it does not
by itself change the numerical bound for that number.

## 1. Local reductions

Write $D(X)=\{x-y:x,y\in X,\ x>y\}$. The weak-sum condition
concerns only triples wholly inside $D(X)$; colours
outside it are not assumed to exist. We may restrict to 30 points and
normalize the two endpoints to $0$ and $1$, preserving all weak-sum
equations. Each endpoint then sees 29 distances, two monochromatic
groups of ten and one of nine by the one-anchor bound.

An endpoint ten-group either splits into five pairs $(t,2t)$, or
is one of two exceptional dilations. The [classification and no-exception
certificate](../no-endpoint-exception/) excludes either exceptional
dilation when the other ten-group exists. Thus each endpoint has ten
prescribed doubling pairs, covering its two complete ten-groups.
Retain all additional pairs given by the [nine-group
classification](../diameter-643/); its remaining unpaired sites are
specified by one of the following four types:

1. a single arbitrary point;
2. one of 1,892 scaled integer lists of length 5, 7, or 9;
3. a scale of $(4,8,10,16,21,32)$ and an arbitrary point;
4. a translate and positive scale of $(0,1,2,3,4,5,6,7,8)$ or
   $(0,6,8,10,11,12,14,16,22)$. All nine share a colour and their
   positive internal differences use only the other two colours.

The [singleton certificate](../unbounded-singleton/) treats every
case with the first type at either endpoint; the present computation
handles all remaining unordered pairs of types.

## 2. Alternating components

Draw each left pair as a left edge and each right pair as a right edge.
Mark every vertex missing one of these edges, including the two
zero-distance endpoint marks. The resulting multigraph consists of
alternating paths and even cycles. Orient a doubling edge from distance
$t$ to $2t$ from its own endpoint. As physical coordinates, the
left and right maps are $x\mapsto2x$ and $x\mapsto2x-1$.
Only $1/2$ can have two outgoing edges, in which case its entire
component is $(0,1/2,1)$. Remove this component when both endpoints
are matched. Every remaining path has just one sink; the sole possible
cycle is the double edge between $1/3$ and $2/3$, since the relevant
two-step affine maps have only their fixed points as periodic points.

From a mark at distance $r$ from its endpoint, $a$ consecutive
steps toward the sink give distance $2^a r-A(a)$ in the same
coordinate, where $A(a)=\lfloor2^{a+1}/3\rfloor$. Joining this to a
mark $t$ with $b$ steps on the same side forces
$2^ar-2^bt=A(a)-A(b)$, with $a+b$ odd. On opposite sides
it forces $2^ar+2^bt=1+A(a)+A(b)$, with $a+b$ even.
The total path length is bounded by the number of pairs on the
two sides. The two arms stay in the unit interval. These facts
give a finite search of exact linear equations with at most four
unknown positive scales and translates.

## 3. Exact search and colour verification

The [implementation detail](arrangement.md) accounts for each
reflection, endpoint merger, path length and free-mark branch.
Full-rank systems give exact rational parameters. For each retained
point system, the cover search extends all pending site–side pairs,
trying both half and twice the corresponding distance where allowed.
This builds every geometric possibility without floating-point tests.
The only additional unmarked component is the cycle just described.

A useful filter is a set of 17 sites containing no nontrivial
three-term arithmetic progression. In any three-colouring of the
edges of its complete graph, some triangle is monochromatic:
some vertex has six same-colour neighbours, and if no edge among
them has that colour, the two-colour triangle argument on six
vertices applies. In the difference colouring a monochromatic
triangle would have to be an arithmetic progression (otherwise
its two smaller positive distances are distinct and sum to the
largest). Thus a verified set of 17 progression-free sites suffices.

Whenever that filter does not apply, a pure nine-group is on the
left. Label it zero, fix the two colours on its internal distances,
and try the possible assignments of the other two colours to the
ten remaining left doubling pairs, five pairs per colour. Propagate
the forbidden monochromatic weak triples and branch until all
possibilities are ruled out. A second checker quotients out the
pair equalities and uses a different exact constraint engine.

Rank-deficient systems are also checked, rather than silently
discarded. The enormous repeated family with nine identical
cross-side arm types cannot have a valid colouring: the nine
right marks occur at a common end (all lower or all upper) of
nine distinct left pairs. At least four must share a left colour
that differs from the right packet's common colour. Their
differences can use neither colour, whereas four distinct sites
cannot have all their distances monochromatic. The remaining
families are lines. The code checks an affine progression-free
17-subset or explicit colour contradictions that can fail only
at a finite list of rational parameters. Every such parameter
is checked separately. No search cutoff is used to prove a
negative result.

## 4. Reproduction and scope

Run `bash replay.sh` with Python 3 and a C++17 compiler supporting
`__int128`. See the README for prerequisites and output checks.
C++ and Python assertions must remain enabled. The complete
branch counts are generated in the logs, not taken as theoretical
assumptions. The geometry search handles arbitrary diameter; this is
different from the earlier finite-diameter enumeration of the
same numerical bound. Together all branches rule out 30 points.

For related work on full-interval weak Schur partitions, see
[Rowley, *A construction for weak Schur partitions*](https://arxiv.org/abs/2005.11707)
and [Vicenzi et al., *FunSearch and Structured SAT Search for Weak Schur
Partitions*](https://arxiv.org/abs/2611.22032).
The distinction between full initial intervals and arbitrary sets
of positive differences is essential. A 29-point construction and
the exact value of WS(5) are not established here.
