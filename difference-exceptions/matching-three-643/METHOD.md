# Three-anchor ten-point geometry

Let T be a ten-element set of integers, ordered increasingly. Suppose
there are three anchor shifts a_i with pairwise distinct labels b_i such
that all T+a_i have their respective labels. All shifted positions are
positive. Every positive pair difference in T is assigned one of the five
labels. These assignments on their union must be well-defined and weakly
sum-free in each label. Call a pair old if its difference has one of b_i.
No labels on the omitted positions are needed for the first lemma below.

For an old pair x<y the compulsory shift belonging to its label is
s=y-2x: the triple y-x,x+s,y+s must use identical addends. Thus all of
T+s bears that label. Distinct compulsory shifts belong to distinct
labels, and there are at most three shifts. In particular, at most one
old edge leaves each vertex by the crossing identity: distinct outcomes
2x+s,2x+t would put two colours at 2x+s+t. At most three enter, one per
shift. This is a forest, because the least vertex in a cycle would have
two outgoing old edges. Thus maximum matching size m equals minimum
vertex cover size; the complement of a minimum cover has 10-m vertices,
all whose pair differences have the two fresh labels. At most four
outgoing edges have a prescribed fresh label from any vertex, since
that group has one more anchor and hence capacity 4. No analogous
incoming fresh bound is being used with old edges present.

## Unbounded result for at most two matched edges

If m<=2, the geometry is one of two known shapes, up to affine
equivalence with positive slope:

    T=(0,1,2,3,4,5,6,7,8,9);
    T=(0,1,3,4,5,6,7,8,9,11).

The first shape has a single old edge, the second two disjoint old
edges. This is stronger than assuming there are at most two old edges:
there is no extra hypothesis on how many edges share their endpoints.
The statement concerns these shapes, not the unconstrained unused
labels or extension to all large intervals.

Run from ws5-study/, standard Python only:

    (cd ../matching-two && python3 -B atlas10.py)

Use src/{eight,at10,atlas,atlas10}.py. A vertex cover of size at most
two may be extended arbitrarily to two points, leaving an eight-point
set Q with only fresh differences. The published classification in ../8-tables.json gives
22 coloured possibilities, up to translation, scaling, and exchange of
the two fresh labels (normalize the first edge). The Q coordinates are
rationally normalized here; the choice of origin simply changes the
compulsory shifts, while their translated positions and all distances
are scaled by the same factor.

For one extra point u enumerate all 3^8 lists of fresh 0, fresh 1, or
old status for its eight edges into Q. Every fresh monochromatic
triangle containing u forces equal adjacent gaps. Each such triangle
limits u to a midpoint or one of two exterior continuations; when
present we can test all the remaining positions directly. Otherwise
test each slot in the ordered list. At most one old edge goes from u
to a later point, at most three old edges come into u. The latter
shifts are u-2x and are distinct; the former, when present, has shift
y-2u and can coincide with an incoming shift only at 3u=2x+y. Test
each such special value independently. In the generic branch treat
all old shifts as distinct, each giving the set Q union {u} plus that
shift. Reject over three, overlaps between palettes as affine identities,
or impossible strict positivity and slot restrictions. If within any
palette an identity a+b=c holds in the variable u, with a and b formally
different, require a=b, and directly test this remaining value (if any).
When none of these tests applies, retain the whole slot as an
overestimate. This gives 82 one-point options: 18 fixed with no old
edge, 38 fixed with one, 4 fixed with two, 22 variable with two.

Combine two such options with u<v and the three possible choices for
their mutual edge. Keep compulsory shifts as affine forms in u and v,
including the new edge if old, merging identical forms. The functions
solve and pos in ../matching-two/atlas10.py apply the following necessary tests:

1. With more than three distinct formal shifts, any four contain two
   actually equal; branch on all six equations for those four.
2. If two different palettes overlap identically, reject unless both are
   old palettes, when their shifts must actually coincide.
3. Enforce strictly increasing positions and positivity of the first
   position plus each compulsory shift. Eliminate a real variable in a
   finite family of strict affine inequalities by requiring each lower
   bound to be less than each upper bound, retaining zero-coefficient
   inequalities unchanged (Fourier-Motzkin).
4. Any within-palette additive identity between formally different
   addends forces their equality.

Every required equation that is not a contradiction eliminates one
variable by exact substitution; then repeat the tests. Not testing
non-forced coincidences can leave false positives, not discard valid
solutions. There are no remaining positive-dimensional outputs.
The 21 fixed outputs (17 and 4) reduce to the two displayed shapes.

## Matching three: bounded projection and SAT

The following ordered geometry and verified replay apply to maximum matching
size three. Reproduce from this result directory. The five proof files are
supplied separately in the archive linked from the README.

    g++ -std=c++17 -O3 -ftrapv src/atlas_stage.cc -o out/atlas_stage
    python -B src/atlas_words.py 7 >out/atlas7.words
    out/atlas_stage 7 <out/atlas7.words >out/stage7.raw 2>logs/stage7.sum
    python -B src/purge7.py prepare 643

Dependencies here: src/{eight.py,atlas_words.py,atlas_stage.cc,
atlas_work.inc,atlas_diagnostics.inc,prop7.py,purge7.py}.
Use checked signed arithmetic as in the build command. A pure core of
q=10-m points is an independent set of maximum size. Choose the
lexicographically first such set in left-to-right order. Its complement
has m points, called extras, each matched to a distinct point in the
core (the m disjoint edges all hit the vertex cover, so each must
contain exactly one extra). The same matching property and lex-minimality
hold after deleting any extras. In particular for each nonempty subset
R of the inserted extras there must be at least |R| old neighbours
in the core. At equality, if R itself is independent, exchanging its
neighbours with R makes another independent set of size q. Thus the
least removed core point must precede the least point of R.

atlas_words uses the same pure graph enumeration as eight.py, with the
size changed to q: both in- and out-degree caps of four for the pure
core alone use the two-colour difference problem and reflection. It gives
6758 binary edge words for q=7 before elimination. In atlas_stage, begin
with the leftmost core point at zero and all other positions as independent
real variables. Add each extra as a new variable in each possible slot.
Use all choices of fresh 0, fresh 1, old for new edges, subject to the
stated degree, matching, and lex restrictions. Impose equal adjacent
gaps on every fresh monochromatic triangle. Repeat the shift, colour,
order, positivity, and forced addition checks above. Now the forms
are homogeneous. Eliminating an equation with positive pivot p replaces
each form v by p*v-v_pivot*equation, retaining a common positive scale;
a common gcd can be removed. Strict feasibility is by Fourier-Motzkin
in pos. In dimension one the common sign is chosen for increasing order.

For efficiency, process only feasible single-extra profiles (slot and
edge statuses into the core). First store every surviving single profile
and its linear position parameterizations. For pairs, store all surviving
pairs of such profiles with all possible mutual-edge colours. Generate
larger subsets in increasing order using every surviving pair, requiring
each pair formed with a new point to occur in the table. This only omits
impossible projections. The same slot is allowed more than once, and
profile repetitions are not disallowed. Later extras do not affect the
validity of any of the tests on their predecessors.

At q=7 the stage logs 929 accepted core outputs, 18262 single projections,
30478 pair projections, and 501 ten-point rows (duplicates allowed).
All 501 have dimension two and three distinct compulsory shifts. After
deduplicating identical rows there are 248 records. No higher-dimensional
cases or unknown shifts remain. For each, translate the first point to
zero and adjust shifts oppositely. All ten positions and three shifts are
now integer linear forms a*u+b*v with real u,v. For an integer embedding
the forms are all integral. To enumerate without missing any:

* Let g=gcd of the first coefficients a. Build (g,h) as an integer
  combination of the coefficient rows by extended gcd. Then put
  w=gcd(b-(a/g)h), so (0,w) is also an integer combination. Both g,w
  are positive; reducing h modulo w is harmless. The pair
  (g*u+h*v,w*v) is integral and every position form has integer
  coordinates in this basis. Conversely all integral pairs are allowed
  before inequalities.
* Choose one form with maximal coefficient gcd k; its primitive form
  is positive and at most 643/k. Extend the primitive form to the rows
  of an integer matrix of determinant one by Bezout. Loop over the first
  transformed integer and intersect the exact integer bounds on the second
  from strict ordering, positive shifts and largest translated point
  at most 643. Retain primitive pairs only. A real colouring on a
  multiple yields a valid colouring on the shorter interval by restricting
  to multiples and dividing the indices. No assumption on the colour
  of any nonmultiple is needed.
* Check the two fresh palettes and all three compulsory palettes directly
  for forbidden sums and overlaps. Deduplicate identical geometries,
  retaining all possible assignments up to exchange of fresh labels.
  This gives 7042 primitive labelled candidates on 1410 geometries.
  For the SAT instance, order the old labels by increasing shift and
  name the label of the smallest fresh difference 0. At every assigned
  site keep the union across all retained candidates for that geometry;
  this one-way relaxation is sufficient.

The SAT encoding has site-colour variables v(z,c)=5z-4+c. For each
position z introduce a prefix gate on(z); force on(z) to imply on(z-1)
when defined, and at least one colour at z. Impose ordinary at most one
and all weak exclusions unconditionally. A geometry selector implies
on(M) where M is its largest compulsory position, and also all its
union-of-label requirements above. Finally at least one selector is true.
An actual colouring need only set the selected prefix true and leave
positions after it empty. Thus a verified refutation works for every
interval length up to 643 at once.

The catalogue is sorted by M, positions, old shifts and finally the list
of site-label pairs. Split it into five blocks of 282 in that order.
For each block separately, n is the largest M in that block. Sites are
1 through n, on(z)=5n+z. The i-th selector in the block, indexed from
one, is 6n+i. The independent replay uses the exact formula generation
in src/purge7.py; no solver library or proof-generation code is needed.

    # Optional original clause order: after reconstructing proofs.tar,
    # extract its five .core.gz files into out/.
    # The README script instead checks in a scratch directory.
    python3 -B src/atlas_replay.py

For just one block with zero-based starting index j=0,282,564,846,1128:

    python -B src/atlas_replay.py "$j" /tmp/atlas.cnf
    gzip -dc out/broad7-643-$j-282.core.gz | drat-trim /tmp/atlas.cnf -I -w -U

For fresh proof generation, PySAT 1.9.dev27 with Glucose4, no custom seed:

    for j in 0 282 564 846 1128; do
      PYTHONPATH=src python -B src/broad7.py 643 "$j" 282 180000
    done

The incremental assumption mechanism is only for proof generation.
Each assumption-terminal empty clause is replaced by denial of the
corresponding selector. The final checker verifies the entire proof by
RUP with no assumptions whatsoever, including every selector denial.
The pilot broadcast7.py includes optional LRAT output on a small block;
it is not used for any of the five blocks.

### Optional arithmetic cross-check

    g++ -std=c++17 -O3 -ftrapv src/families.cc -o out/families
    g++ -std=c++17 -O3 -ftrapv src/planes.cc -o out/planes
    out/families <out/stage7.raw >out/families7
    out/planes 643 10000 <out/families7 >out/planes7
    PYTHONPATH=src python -B -c "from records6 import *;assert json.load(open('out/catalog7-643.json'))==json.loads(json.dumps(sorted(tables('out/planes7'))))"

This takes the integer row lattice generated by the normalized position
coefficient vectors. The compulsory shifts are integer combinations of
the same rows. Transform to a basis of that lattice using row Hermite
elimination and express every position in that basis. Integral positions
are now equivalent to integral basis variables. Apply only unimodular
column operations afterwards to canonicalize the span. The 501 rows
collapse to 43 families. planes.cc projects the inequalities one
variable at a time by Fourier-Motzkin, rounding down integer upper
bounds where all remaining coefficients share a factor, and enumerates
the resulting intervals. It tests only tuples with coprime coordinates.
There are 1946 primitive geometry points before the final palette
checks, 1452 after just the old-palette and cross-colour tests, 1410
after checking possible fresh labels by the retained edge words, with
7042 fresh-labelled possibilities. The final catalogue was checked
to coincide exactly with the separate Python enumeration.
