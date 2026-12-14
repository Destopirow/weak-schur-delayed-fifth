# A fourth-site gap in a 104-position weak Schur projection

A weak colouring has no monochromatic triple a, b, a+b with
positive distinct addends. A colour name is immaterial; an orbit
is taken under all permutations of the colour names.

**Theorem.** The exact maximum length for a weak four-colouring of
the interval with site 4 removed is 107. For a weak five-colouring
whose first 104 sites contain a colour exactly once, at site 4,
the exact maximum full length is 111. There are 202,680 orbits at
the latter endpoint. Separately, no weak five-colouring through
208 can have a colour whose only *even* occurrence is site 8.
These are restricted statements. No assertion is made here about a
singleton at an arbitrary other location.

## Base census

Enumerate the induced weak triples on [1,104] minus {4}. At each
node choose an unfilled site and try every permitted used name
and a single name for unused colours, which are interchangeable.
The pivot only uses domain sizes and parity; it does not omit
branches. On assigning x with a colour, its sum and positive
difference with any previously assigned same-colour y mark
future sites where that colour is forbidden. The pair has distinct
members. If a marked site equals x or y, it is already occupied
and is never queried as an unused site. Thus an actual triple is
excluded exactly when its last site is considered. The code uses
a reflected bit mask to compute negative-direction differences.
All successful base colourings use all four names.

For a full base, continue assigning the next integers in order
with the same four names, leaving site 4 out. The resulting
numbers of orbits at lengths 104, 105, 106, and 107 are,
respectively, **61,264; 28,672; 44,864; 13,568**. There is no
continuation to 108, hence none beyond it. Reference witnesses
and full census are included. The independently rebuilt
enumerator matched the four base bins and all extension totals.

Partition base colourings by the first occurrence positions of
the three colours not first used and by the normalized word on the
first ten sites excluding the hole. There are exactly four
classes, with counts 26,144, 384, 1,776, and 32,960. Keep the exact
marginal domain at each site in each class. Explicit weak triples
and the class key reconstruct exactly the proper list of base
words in each bin: every original word survives, and the regenerated
count equals the exact census.

## Returning the missing site as a fifth colour

Give site 4 the new label, and leave the 103 other base positions
unchanged. Their weak sum constraint is automatic under this
addition, since the new label appears only once. Recurse on every
possible fifth-colour extension, now allowing all five labels at
each new site. The only new forbidden triple is decided by two
distinct complementary summands already coloured. The first four
labels are normalized by first use, and the reserved fifth label
is determined by site 4, so every orbit is counted exactly once.
Through 111 there are 202,680 orbits; no branch reaches 112.
A length-111 colouring printed in the reference result is a lower
witness.

## The even-position obstruction at length 208

Suppose the only even site carrying some label is 8. Divide all even
indices by two. Their word is one of the four base classes above,
with the special label at scaled site 4. For each class fix only
the even sites whose class marginal is a singleton. Write odd sites
as 2i-1 with 1 ≤ i ≤ 104. If an even site with a fixed label is the
sum of two distinct odd sites, or their positive difference, those
two odd sites cannot both carry that label. At each odd site also
require at least one label. These are necessary conditions; no
other restrictions on either unknown half are needed.

Direct independent enumeration of triples on [1,208] reproduces
the four necessary clause multisets. Each formula has 520 variables
and respectively 4,875, 7,543, 7,184, and 6,455 clauses, with
repeated rows retained. All four proof traces pass RUP verification.
Therefore none of the four even classes can be combined with any
legal odd word under this hypothesis.

## Context

The unrestricted bounds remain 207 ≤ WS(5) ≤ 641. For the lower
constructive precedent, see [Vicenzi et al.](https://arxiv.org/abs/2611.22032)
and the Rowley construction discussed there. This theorem only
eliminates two explicitly specified kinds of singleton colour at
length 208; it does not establish that every colour occurs at
least twice in either half without considering the other possible
hole positions.
