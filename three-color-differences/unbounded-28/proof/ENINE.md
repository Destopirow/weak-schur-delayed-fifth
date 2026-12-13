# An exceptional ten-packet excludes the colour-2 nine-packet

Translate an endpoint to zero and consider only positive differences of
the selected positions, weakly three-coloured. If X=pE is one of the
exceptional ten-packets E1,E2 from THIRTY.md, put colour 0 on X, colour
1 on p times 1,2,4,8 (and 11 for E2), and colour 2 on p times 3,5,6,7.
Then at most eight selected positive positions have colour 2. The
orientation is important: this proof says nothing by itself about how
many positions may have colour 1.

Together with the exclusion of two ten-packets including an E (CROSS.md)
this rules out any endpoint E on a hypothetical 29-point set: the sizes
10+10+8 and 10+9+9 are both impossible in that case. Here is an
independent computational proof of the nine-packet exclusion, using the
two-dyad restriction in CROSS.md as an input lemma.

## Catalogue of Y

Suppose Y consists of nine such positive positions coloured 2. Take all
192817 edge words of logs/nearten, as generated and justified in
TWENTYNINE.md. Both orders of its fresh colours are considered. Interior
2-edges on Y are dyads and have distinct starts and ends, matched in
increasing order. Two disjoint dyads with all four cross edges of colour
0 are impossible, by the two-dyad restriction: its one exception requires
colour 1 on the dyads. Remove all words containing such a pair.

On the remaining 9774 words impose all monochromatic-triangle equations
in the nine positive gaps of Y (origin included). The elimination and the
additional equations from formal monochromatic sums are exactly those
of TWENTYNINE.md; here no shortcut is taken for matched coordinates.
Reject a formal sum of distinct-coloured lengths only if they are
required equal and differently labelled, not merely proportional. The
output of enine.py consists of 4768 rays Y_i=q V_i with q>0 and 966
lists Y_i=U V_i1 + V V_i2 with free U,V positive, subject to the actual
positions being strictly increasing and positive. Scale all the
coefficients by one common denominator, and then divide all together by
one common gcd. There are 4060 discarded words and 5734 retained words.

## Weighted matrix demand

Consider the colours of the distances between X (rows) and Y (columns).
Let the central rows of X be 10..17 for E1 and 12..17 for E2 in units of
p; write 2m for their number. By the ten-site column enumeration of
CROSS.md a column has at least m central entries of colour 0 unless
its Y position forms a progression with two X sites. Such a column
requires Y_i=z p/2 for z among a+b,4a-2b,4b-2a for a,b in E. Discard
nonpositive or overlapping positions. At every possible z enumerate
all weak colourings of the distances on 0,X and that single position
using its prescribed label 2 and the prescribed E-palette. At an
impossible z no actual exception is needed. List the possible gain
m minus the minimum number of central 0s whenever positive:

    E1 12:1 14:2 25:2 27:2 29:2 31:1 33:1 38:3 40:2 42:1
    E2 12:1 14:1 27:2 29:3 38:3 42:2 44:1 46:1

Let a be the independence number of the graph of 0-edges on Y, computed
directly and always <=4. In one central row indexed by x, at most a
entries can be 0 unless x and the ends of a 0-edge ij are in progression.
Indeed remove one endpoint from every such edge; the 0s remaining are
an independent set by the monochromatic-triangle rule. Give every such
progression weight one. The upper and lower counts in the 9 by 2m
rectangle prove that the total active weight, including the exceptional
columns with the gains above, is at least m(9-2a)>0.

## Projection

For a one-parameter Y use U=q, V=0 and zero second coefficients.
Every weighted event has the form d p=r U+s V, with d positive. For a
column use 2Y_i=z p. For a row x=p h use
2h p = Y_i+Y_j, 4Y_i-2Y_j or 4Y_j-2Y_i for a 0-edge ij.
Normalize by the gcd, and accumulate weights at equal rows. Discard a
two-parameter equation only if U/V cannot lie in the positive open
interval satisfying 0<Y_1<...<Y_9 and 0<r U+s V. The interval is
obtained by intersecting all strict one-variable inequalities; only
integer cross-products are used.

For a one-parameter Y, reaching the demanded weight fixes p/q. For a
two-parameter Y, any equation alone of sufficient weight is kept as a
whole line of ratios. Otherwise choose the first active equation, and
intersect with all later equations of insufficient weight, summing all
weights for identical positive U:V, including the first equation once.
All actual cases are covered because if a sufficient single equation is
active its entire line was already retained. The resulting records are:

    E    dim(Y)   weighted rows   sufficient single   pair records
    E1     1        1437868             21327                 -
    E1     2         310115              1292            306018
    E2     1        1123643            105023                 -
    E2     2         238789             18399            347766

## Colouring and exceptional roots

Test the prescribed colours on D({0} union X union Y), propagate
distinct-addend weak triples, split nonsingletons as needed, and reject
empty domains. Remaining domains disconnected from any still relevant
constraint need not be split. The numerical tests use ordinary integers.

On a retained line, encode two-component vectors by x+10^9 y up to
sign. Each position coefficient has absolute value <10^9/20, asserted
at runtime. No addition, subtraction or equality on up to three
distances can create an accidental equality; for a formal triple of
distinct lengths the same signed relation holds on every
specialization. Taking positive lengths one must equal the sum of the
other two as long as they are nonzero. They are nonzero on any valid
specialization because the underlying points are distinct. If a triple
is used during propagation or a conflict, record all positive ratios
making two of its three lengths equal up to sign. For an assignment off
the recorded roots, a real solution lifts to a solution of the relaxed
formal constraints even if other distances happen to coincide. Therefore
a failed formal search excludes the line off those roots. Permanent
collisions, such as two identically equal distances of conflicting
prescribed colours, never require exceptions. All 1292+18399 line tests
give contradictions, and the exceptional roots are added to the
numerical cases. Deduplicate per word and E type. In total the program
tests 282178 and 1010605 numerical tuples respectively, including order
and overlap rejections, with zero survivors. No assumption on diameter
or any colour outside the positive differences is used.

## Reproduction

From ws5-study, first reproduce logs/nearten from TWENTYNINE.md and
the column and two-dyad lemmas of CROSS.md. All assertions enabled.

    flags='-std=c++17 -O3 -march=native -fsanitize=signed-integer-overflow -fno-sanitize-recover=all'
    python -B src/enine.py >logs/enine
    python -B src/eneed.py >logs/eneedbase
    g++ $flags src/eneed.cc -o out/eneed
    g++ $flags src/ecol.cc -o out/ecol
    out/eneed <out/eneed.in >out/eneed.lst 2>logs/eneed
    out/ecol out/enine.lst <out/eneed.lst >out/ecol.lst 2>logs/ecol
    test ! -s out/ecol.lst
    tail -2 logs/ecol

The two final rows are 0 1292 0 282178 0 0 and 1 18399 0 1010605 0 0.
