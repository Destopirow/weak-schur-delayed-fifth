# Exact parity thresholds for five-colour weak Schur partitions

**Theorem.** For five-colour weak Schur partitions, restricting the odd
positions to at most two colours gives an exact maximum length of
**133**. If every colour used on the odd positions must also occur
on an even position, the exact maximum is **98**. We classify and
count every extremizer for both restrictions.
Neither statement changes the unrestricted WS(5) bound.

## One refutation of lengths 99 through 134 and all off-template 98-words

For each position i use an activity variable h_i and five colour
variables x_(i,c). The clauses h_98 and h_i ⇒ h_(i−1) make the
active set an initial interval of length 98–134. Each active
position has exactly one colour; an inactive position has none.
Only labels 0 and 1 are available on odd positions; fix the colour
of 1 to 0 and order labels 2, 3 and 4 by first appearance on evens.
For each distinct-addend triple a<b and a+b≤134, forbid it being
monochromatic. These clauses do nothing when any of its sites is
inactive.

Finally require each of labels 0 and 1 to appear at some even site.
If all actual odd labels appear on evens, naming them this way is
possible. If there is only one actual odd label, name it 0 and
choose a second even label as 1: every interval in this range
contains the even weak triple 2+4=6, so the evens use at least two
labels. Conversely if the formula were satisfiable every odd
label of the resulting word would occur on evens. There is no
extra assumption on where or how often labels appear.

One more clause allows h_99 or a violation of the length-98 template:
label 0 on odds 1 through 49 and label 1 on odds 51 through 97;
label 0 at 98 and nowhere earlier on evens; label 1 first on the
evens at 48. This clause makes the formula ask for a counterexample
to the template at length 98 or a word of length at least 99.
The resulting 804-variable, 14,862-clause formula is refuted by
the attached reverse-unit-propagation proof. No solving assumptions
or additional unverified pruning clauses are used in checking.
The file [witness-98.txt](witness-98.txt) supplies a directly
checked length-98 word with both odd labels on evens.

Use Blanchard, Harary and Reis,
[*Partitions into sum-free sets* (2006), Theorem 1](https://www.emis.de/ft/19362#page=2):
their first unavoidable length for four weak colours is 67, i.e.
WS(4)=66. In a word of length 134, the evens divided by two give
a weak Schur partition of [1,67]. This segment uses all five
colours, including any odd colours, which is impossible by the
refutation. By taking the prefix of length 134, no longer word
satisfies the two-odd-colour restriction either. In particular
the 98 bound also holds for lengths beyond the tested range.

## The complete shared-parity extremizers at length 98

In the template write A for label 0 and B for label 1. After halving
the first 48 even positions, take any weak four-colour word of
length 48 in which B first appears at site 24. The other three
colours are named in first-occurrence order. Add A at position
98 and give the first 25 odds A and the last 24 odds B. This is
both necessary (by the exclusion) and sufficient. For A the sum
of any two distinct odd positions is at most 96, and their
difference is at most 48; the only even A is at 98. For B the sum
of two distinct odd positions exceeds 98, and their difference is
at most 46; no even B occurs before 48. Only the four-colour weak
constraints on the initial even word remain.

There are **106,429,168** orbits under renaming, or
**12,771,500,160** labelled extremizers. The first 23 entries of
the even word must use exactly three colours, as WS(2)=8 and B
first occurs at 24. Exhaustion gives three possible normalized
prefixes. When counting tails on [25,48], two tail numbers cannot
sum within range. A tail colour can be removed if it is the colour
of both elements of a distinct-addend pair in the prefix whose
sum is that tail site. Two tail sites whose difference has prefix
colour c cannot both use c. Label B is unconstrained in the
tail: its first site, 24, sums with any tail site beyond 48.
Direct recursion on the remaining tail domains gives
33,531,944, 25,915,080, and 46,982,144 words for the three prefixes.
As all five colours occur, each orbit again has 120 labelings.
See [the exact tail counts](COUNT-98.txt).

## A matching witness and all extremizers at length 133

A witness uses one exclusive colour on the 67 odd positions, and the
four colours of a length-66 weak Schur partition on the doubled
even positions. The witness here uses Example 1 of
[*Lower bounds on the weak Schur numbers*](https://emis.de/ft/19386#page=3)
as its even seed. Odd + odd is even, so the all-odd class is weakly
sum-free. The generator also directly checks every triple of the
resulting 133-position word.

The optional-prefix refutation excludes length 133 with both available odd labels on evens, so
in every admissible length-133 word at least one
colour used on odds is absent on evens. The even subword must use
at least four colours because $WS(3)=23$; hence it uses exactly
four, and there is a unique odd-exclusive colour $A$.

Choose a four-colour weak Schur partition on $[1,66]$ for the evens.
Either give all odds colour $A$, or select an even colour $B$ and
use it on a nonempty subset of odds, leaving the rest colour $A$.
Index the odds by $i=1,\ldots,67$, with position $2i-1$.
Put an edge between $i<j$ precisely when the even seed's $B$ class
contains at least one of $j-i$ and $i+j-1$ (ignore numbers outside
$[1,66]$). Then the subset given $B$ must be independent. Indeed,
for the two odds the only possible weak Schur triples involving
an even of colour $B$ use their difference or their sum. There
are no other mixed-parity obstructions. Conversely every such
independent set gives a valid word; the all-$A$ choice is counted
once rather than once per candidate $B$.

## Exact census up to colour renaming

There are **8,634,614,413,614** extremizers up to a global permutation
of the colours, or **1,036,153,729,633,680** words with fixed colour
labels. The largest independent sets have size 24. Thus every
extremizer has at least 43 odd positions in its odd-exclusive
colour, with exactly 1,137,378 orbits attaining 43.

The [four-colour catalogue](even-66-catalogue.txt.gz) contains
29,931 distinct length-66 words, normalized by first occurrence on
the evens. The count agrees with [Blanchard, Harary and Reis,
Section 6](https://www.emis.de/ft/19362#page=7). The verifier checks
all entries for weak sum-freeness and normalization, so matching
the published exhaustive count certifies that none are missing.
Their four classes give 3,029 distinct bit masks for colour B.
For each mask, count its independent sets by size, using
I(G,z) = I(G−v,z) + z I(G−N[v],z). Weight the result for positive
sizes by the multiplicity of the mask among the even partitions.
The empty choice contributes one per even partition instead.
All words use five colours, so each colour orbit has exactly 120
labelled words. The complete size distribution is in [COUNTS.txt](COUNTS.txt).

With the even word fixed, any allowed odd arrangement can be
recoloured back to all A one site at a time by deleting members of
its B-independent set. This statement does not assert connectivity
between different even words.

## A general construction

Let H(k) be the largest length of a k-colour weak Schur partition
whose odd sites use exactly two colours and both appear on evens.
For k≥3, put t=WS(k−2). Double a length-t weak partition in k−2
colours on the first t even sites. Give odds through 2t+3 a new
colour A and the later odds through 4t+5 a new colour B. Give
even positions 2t+2 through 4t+4 colour B and the final position
4t+6 colour A. This yields H(k)≥4WS(k−2)+6. The distinct A odd
sums are at most 4t+4 and their differences are smaller than the
only A even. The B odd sums exceed the terminal length and their
differences are at most 2t. Two distinct B evens also sum beyond
the end of their class. These observations cover all weak sums
in the two new colours. For k=5, t=23, and the lower construction
attains the sharp bound of 98 established here. No general
matching upper bound is claimed.

## Replay

With Python 3, Bash, gzip and [DRAT-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985):

    bash replay.sh /path/to/drat-trim

The formula is generated locally with no solver dependency.
The [verification record](VERIFICATION.md) provides exact counts.
The script verifies both witnesses, the formula hash and the
refutation in RUP-only mode. The source refutation was also
converted to LRAT and verified with a separate checker. The
compressed file contains only the addition lines of that
checked zero-RAT proof, in their original order:
retaining unused clauses cannot invalidate an existing unit
propagation derivation. Each distributed projection was then
verified directly in RUP-only mode.

Run `bash count.sh` separately with a C++17 compiler (GCC or Clang
with 128-bit integer support) to verify both censuses. It first checks the length-98 tail counts, then verifies the
length-66 catalogue, regenerates every independence polynomial using a second
implementation and compares it with the table produced by
`reference_poly.cc`. Then it checks the aggregate counts.

Search terms: weak Schur number WS(5), five colors, two odd colours,
odd palette, parity restriction, 133, 134, independent set, exact
upper bound, SAT certificate, weakly sum-free partition.
