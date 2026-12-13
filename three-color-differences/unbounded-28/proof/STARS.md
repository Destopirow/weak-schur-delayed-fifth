# Four and five chains at 29: contact arrangements

**Computational claim: |X| <= 28.** Assume 29 points including 0, with only their
positive differences weakly three-coloured. In addition to the cases
in PACKET29.md, consider the remaining matched ten-packets A (colour 0).
Label the dyads by i=0,...,4, writing their sites 2t_i,4t_i; we may
double all coordinates when necessary. The 18 extra vertices are
positive with colour 1 or 2. The calculation below has no diameter
bound. Together with THIRTY.md (anchor bound and ten-packet
dichotomy), CROSS.md and ENINE.md (exceptional exclusion), and
PACKET29.md (matched one through three chains excluded), this rules
out 29 points. It is not, by itself, an improved numerical upper
bound on WS(5).

## The two words

The indices of the sites in A are 0 to 9. The 45-digit colour words
in increasing lexicographic index-pair order are

    011112222111122220221122221122022112211011110  five chains
    011112222111122220221122221122022112211011010  four chains.

In the latter case impose t_4=4t_3. Neither type admits any clean
column (PACKET29.md). We will use that fact at the last step only.

In the five-chain word each dyad has internal edge 0; every cross
between dyads i,j has the same fresh label c_ij. On the ten unordered
pairs ij, called buckets, label 1 occurs at 01,02,13,24,34 and label
2 at the complementary five. In the four-chain word only the edge
between sites 7 and 8 is changed, from 1 to 0.

## Marks

For an outside vertex z, read the column of ten labels on its distances
to A. If both entries in a dyad are 0 then z is one of 3t_i,6t_i,
since the three sites form a monochromatic triangle, hence a progression.
There are at most TEN such outside sites in total (not five).

Otherwise pick one nonzero entry from every dyad. For a binary word
on the five dyads consider the buckets whose label agrees with both
chosen entries. All 32 words give at least two such buckets. Pick the
first adjacent pair of such buckets in lexicographic order, or the
first pair if none adjacent. This gives a list of 15 pairs: the ten
monochromatic length-two paths in the two five-cycles and the five
disjoint pairs 01:23,02:14,03:24,04:13,12:34. Every permutation of
the five dyads preserving the two cycles up to exchange preserves this
list. There are 20 such permutations, transitive on the buckets. In
particular the only partners of bucket 01 are 02,13,23.

In the four-chain case, if either site 6 or site 9 has a nonzero
entry, select it. This avoids the changed edge. Otherwise sites 7,8
are nonzero. The changed edge is harmless unless both entries are 1.
Thus the one further exception class consists of vertices with column
0,1,1,0 on sites 6,7,8,9. At most four such vertices can occur:

* Normalize those four sites to 6,12,24,48. If the distance between
  two exceptional vertices has colour 0, then the pair must form
  progressions with both 6 and 48. For two prescribed sites 0,1
  the possible pairs are (-1/3,1/3),(1/3,2/3),(2/3,4/3) (solve the
  two progression equations). Hence the positive pairs here are
  (20,34) and (34,62).
* A colour-1 distance likewise requires the pair to form progressions
  with 12 and 24. The three candidate pairs (8,16),(16,20),(20,28)
  are impossible because they force the colour-0 triples 2+10=12,
  10+14=24 and 6+14=20 respectively, using gaps to 6 and/or 48.
* On removing the possible vertex 34 all exceptional distances have
  colour 2, so at most three vertices remain.

It follows that we require at least K=8 (five chains) or K=4 (four
chains) distinct outside sites z, called marks, with two selected
buckets. These sites are not in A. In the theoretical count discard the entire list
of ten sites 3t_i,6t_i in advance, whether or not their columns are
exceptional. The actual contact computation discards the sites 6t_i
and may keep 3t_i, an overestimate which does not harm the proof.

## Contact equations

For each selected pair of buckets, choose one representative in
each participating dyad consistently, including at any shared dyad.
Then z is a midpoint or extrapolation from the two representatives in
each selected bucket. Equating the two expressions gives a nonzero
integer linear equation on the five t_i. Omit equations with all
nonzero coefficients of the same sign, then normalize by the gcd with
first nonzero coefficient positive. starpairs.py uses 955 equations,
each with records of z (the first expression), and the two buckets.
The only equations supported at two dyads force a repeated site and
can be ignored. Each of the 925 other equations belongs to just one
of the 15 bucket pairs. Of these equations, 730,155,40 have 1,2,4
records respectively (an upper bound on the number of distinct marks
they can supply). All the preceding finite facts are checked by the
contact generators, including the bucket symmetry.

## Initial branches, five chains

Select any eight required marks and their contact records. For a bucket
consider the rank of the resulting equations incident with it. If any
rank is >=2, by symmetry take that bucket to 01. Its 191 candidate
equations only involve t_0,...,t_3. For rank two enumerate all pairs of
independent rows. Normalize the six minors of each pair to group equal
two-dimensional row spans. Any active row in the span occurs in such a
pair, so retain the span if the union of recorded formal positions could
supply at least two marks. Two generating equations suffice. This gives
14446 S2 branches. For rank three enumerate all independent triples,
recover the positive projective rays of the first four variables by
cofactors, discard repeated vertices, already conflicting prescribed
labels and already forbidden sums among these eight sites and 0, and
test that at least two distinct positions can be marked at 01. The
result is 37244 T branches, each with the free fifth scale. A fourth
independent equation cannot have a positive common solution here.

If all ranks are <=1, distinct selected equations must occupy disjoint
pairs of buckets, i.e., a matching of size at most five. An equation
is heavy if it has at least two records. With two or more heavy
equations select any two, and canonicalize the pair under the 20
symmetries; this gives 652 branches. Otherwise reaching eight marks
requires one equation of weight 4 and four of weight 1. The matching
must be perfect. Enumerate all six perfect matchings on the bucket
graph and each possible heavy row. For any fixed second edge of that
matching one may use all its equations as partners to the heavy row;
pick the edge adding the fewest new branches. This increases the total
to 700. These branches replace the S1 lines of starbase. In particular
the initial S1 pilot logs are NOT needed for the proof.

## Solving lower-dimensional branches

Represent scales as t=Bv where columns of B are independent integer
vectors. All parameters v are positive multiples of individual original
scales. To impose a new projected equation e, choose the first pivot p,
make its coefficient positive, and use columns e_p B_i - e_i B_p for
i other than p. Drop common gcds. This maintains the parameter
invariant. Discard identically nonpositive scales, identical A sites,
and conflicting labels on identically equal absolute lengths. In the
four-chain case start with the sole relation t_4=4t_3; no mark equation
holds identically there, so use every feasible projected mark equation
in turn. No five-dyad symmetry is applied in this case.

In each branch group the projected rows by primitive equation, dropping
strictly impossible ones. Let k be the number of formally distinct
potential mark coordinates on identically zero rows. Drop coordinates
with no positive coefficient, or identically equal to a site of A or
6t_i. Any remaining projected row can add at most the number of its
formal coordinates (counting records instead is also safe). If k>=K,
use the full branch in the next section. Otherwise:

* In two parameters sort the ratios fixed by the nonzero projected rows.
  At each positive ratio add their upper estimates to k. Test only
  ratios reaching K.
* In three parameters examine each individually sufficient projected row
  by the preceding two-parameter method. For the other cases take the
  first active row and intersect with all later rows that are not
  individually sufficient. After eliminating its pivot group their
  intersections by the positive ratio of the remaining two parameters.
  Add all estimates including the first row, and test only ratios reaching
  K. This covers any actual assignment: if a sufficient single row is
  active it has already been covered separately.

On obtaining a numerical tuple, require it positive, normalize, and
test all prescribed labels on A and its gaps, all weak triples among
these, and the actual number of distinct positions in active contact
records. Record the surviving rays (N). The flats with k>=K are recorded
as P in dimension two and OPEN 3 in dimension three; these are not
omitted. All numerical tests use integer arithmetic.

## Closing flats

starclose.cc tests the 135 ordered witness slots of PACKET29.md.
At least eighteen of these must occur simultaneously since there are
no clean columns. For each slot, pin the corresponding monochromatic
triangle and disallow 0 at the outside site. For a pair of slots require
distinct sites and check the joint positive differences as well. The
solver precomputes fixed colours and unary forbiddances from all pairs
of fixed lengths, then propagates binary and ternary constraints, with
ordinary branching. Every weak triple actually used in a deletion or
conflict supplies a list of exceptional equations making two of its
lengths equal up to sign, as in PACKET29.md. A failed check rules out
the slot or pair away from that list. The implementation uses an
integer radix of 10^6 (three parameters) or 10^9 (two). Every absolute
coefficient of B is asserted below one hundredth the radix. Sites,
continuations and distances have coefficient bounds 4,12,24 times the
bound on B, respectively; a sum or difference of two distances therefore
stays below half the radix. Formal triples obtained by adding distances
are genuine signed identities, hence valid on specialization apart from
the recorded exceptions.

Let k be the number of single-slot survivors. If k<18 then in dimension
two test only equations occurring on at least 18-k different failed
slots, since distinct normalized equations have different positive
roots. In dimension three recurse on every exceptional plane from a
failed slot. If k>=18, bound the clique size on the graph of generic
surviving pairs. When it is below 18, take the union of all exceptional
equations from failed slots and pairs. In all cases where a clique of
size 18 is possible the program prints OPEN to stderr; no such case
is permitted in a completed proof. Equal two-dimensional spans are
deduplicated by their normalized ten minors up to the permitted dyad
permutations. This is safe: these minors determine the whole plane,
and the positive parameter requirements discard no physical point on
it with positive scales. Numerical rays from specialization are retained
whenever positive with valid prescribed palette, without requiring a new
mark test. Canonicalize numerical tuples by the same symmetries.

## Closing numerical rays

For each numerical tuple, use starturbo.cc with the integer CSP and
exact pair graph of packetcheck.cc from PACKET29.md. Unlike the
generic check, require only K'=14 witnesses for four chains (discard
the four possible special columns 0,1,1,0), still 18 for five chains.
There is no reliance on generic arithmetic in this last step.

Score a witness at z two if the internal edge colour is 0, one
otherwise. Every required outside site z has witness score at least
two in total across all compatible slots. Indeed if any dyad has both
column entries 0, there is a single witness of score two, and
otherwise our choice of nonzero representatives gives two distinct
fresh buckets, hence two slots of score one each. This argument uses
**all** columns except the special four, even at 3t_i or 6t_i. It does
not require these fresh records to have been selected by the contact
computation. It suffices to discard a tuple when fewer than K' distinct
sites reach score two after any of these tests:

* Check the unary constraints on the outside site (colour not 0) and
  its two prescribed distances to the packet. A label must not
  contradict a fixed colour or be precluded by a pair of fixed colours.
* Check the entire one-witness CSP for each remaining slot, without
  ever needing to test a site whose total was below two.

Finally, in the graph on the surviving slots from sites of score at
least two, test whether some clique of size K' is possible by greedy
independent-set covers and exhaustive branching. Witnesses at the same
location are not adjacent. Any actual K' sites would give such a clique
by choosing one slot at each site.

## Commands

From ws5-study, after the files for PACKET29.md have been generated.
Run with all assertions, including the signed-overflow sanitizer.

    flags='-std=c++17 -O3 -march=native -fsanitize=signed-integer-overflow -fno-sanitize-recover=all'
    python -B src/starpairs.py
    python -B src/starmatch.py >logs/starmatch
    for n in starbase starline starflat starclose starturbo; do
      g++ $flags src/$n.cc -o out/$n
    done
    g++ $flags -DFOUR src/starflat.cc -o out/starfourchain2
    g++ $flags -DFOUR src/starclose.cc -o out/starclose4
    out/starbase <out/stars.txt >out/stars2.lst 2>logs/starbase2
    out/starline out/stars2.lst <out/stars.txt >out/starline2.lst 2>logs/starline2
    out/starflat out/stars2.lst 45 7300 <out/stars.txt >out/starflat2-45.lst 2>logs/starflat2-45
    out/starflat out/stars2.lst 7300 14491 <out/stars.txt >out/starflat2-7300.lst 2>logs/starflat2-7300
    out/starflat out/starmatch.lst 0 700 extra <out/stars.txt >out/starmatching.lst 2>logs/starmatching
    out/starclose <out/starmatching.lst >out/starmatchclose.lst 2>logs/starmatchclose
    out/starclose <out/starline2.lst >out/starline5close.lst 2>logs/starline5close
    LC_ALL=C sort -S 90M -u out/starmatchclose.lst out/starline5close.lst >out/starline5uniq.lst
    out/starturbo out/surplus-0.in <out/starline5uniq.lst >out/starturbo5a.res 2>logs/starturbo5a
    bash src/fastfinish.sh >logs/fastfinish 2>&1

    out/starfourchain2 - 0 0 <out/stars.txt >out/starfourchain2.lst 2>logs/starfourchain2
    out/starclose4 <out/starfourchain2.lst >out/starfourclose.lst 2>logs/starfourclose
    LC_ALL=C sort -S 90M -u out/starfourclose.lst >out/starfouruniq.lst
    out/starturbo out/surplus-1.in <out/starfouruniq.lst >out/starturbo4.res 2>logs/starturbo4

Read all completion summaries; require zero OPEN families and zero
numerical pair-graph survivors. The S lines of stars2.lst are ordered
as 45 S1 then 14446 S2 lines; only the S2 range is needed in these
commands. The S1 case is replaced by the 700 branches above.


The starclose completion line is `end rows rays open symmetries cpu`.
Require open=0 for logs/{starfourclose,starmatchclose,starline5close,
ray5b,ray5c}. The starturbo completion line is
`end rays unary singles after links hits largest cpu`, namely input rays,
rays passing unary checks, single-witness CSP tests, rays passing the
single tests, pair tests, surviving rays, largest input scale (first
four for four chains), and CPU seconds. Require hits=0, with empty
.res files, for logs/starturbo{4,5a,5b,5c}. The 5a phase merges the
low-rank matching branches and the T branches. Phases 5b/5c process
the two parts of S2, removing rays identical to earlier ones. The
commands intentionally retain all duplicates up to sorting.

    run    rays       unary      singles     after   links    hits
    4      3120670    1424013    32249550       0        0       0
    5a     1277821     310344     8899118     175    66262       0
    5b       83700       9882      280696       0        0       0
    5c      184778      31104      897440       0        0       0

The total for five chains is 1546299 distinct numerical rays.
All five starclose runs ended with zero open families; in input
order (four, matching, T, S2 first part, S2 second part), starclose
counted respectively

    rows     rays      open  symmetries
    610591   4521796      0      1
    793250   1560074      0     20
    179586    180639      0     20
    635975    708649      0     20
   2535386   2735094      0     20

The 5c row includes six three-dimensional branches, all closed by the
witness test and its specializations. No CPU cutoff or preassigned
maximum value of a site was used.
