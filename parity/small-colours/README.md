# Odd-palette thresholds with three and four weak Schur colours

Here a weak Schur word of length N forbids a monochromatic
a+b=c with a<b. Let O(k) be the maximum length with at most
two colours on odd sites. Let H(k) impose the additional requirement
that every odd colour also appears on an even site. At the maxima
of H(k) below both odd colours are used.

| Total colours k | O(k) | Orbits at O(k) | H(k) | Orbits at H(k) |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 17 | 52 | 14 | 7 |
| 4 | 47 | 14,021 | 38 | 195 |
| 5 | 133 | 8,634,614,413,614 | 98 | 106,429,168 |

Orbits identify only global permutations of colour names. All
extremizers in the table use all k colours. The full five-colour
arguments and certificates are in [the companion note](../two-odd-colours/README.md).

## The small shared-palette exclusions

Use the optional-prefix encoding from the companion note. This
makes one SAT instance cover a whole range, because the property
of sharing labels across parities need not survive taking a prefix.
For k=3 the formula covering lengths 15–18 with both odd labels on
evens has 72 variables and 316 clauses. It is unsatisfiable.
The seven length-14 representatives are directly enumerated in
[COUNTS.txt](COUNTS.txt), including three outside the two-block
template exhibited below for k=4.

For k=4 a 240-variable, 2,044-clause formula covering lengths
38–48 is unsatisfiable when a single guarded clause blocks the
following template at length 38 and does nothing at longer lengths.
Label A is on odds 1 through 19, label B on odds 21 through 37.
The only even A is at 38, and the first even B is at 18. Thus the
first 18 even positions, divided by two, may be any weak Schur
configuration using just the three colours other than A, with B
first at index 9. Sufficiency follows by parity: the sum of two
distinct A odds is at most 36, and the even A is 38. The positive
difference of two B odds is at most 16 and their sum exceeds 38;
the earliest even B is 18. Checking the ordinary weak Schur
condition on the even subsequence therefore completes the test.
Exhaustive enumeration gives 195 normalized configurations.

For either k, an overlap word above the tested range is also
impossible: the prefix of length 18 (k=3) or 48 (k=4) has more
than WS(k−1) evens. It therefore uses all k labels on those even
sites, putting it among the refuted optional-prefix cases.
An odd singleton palette does not evade this test: if its one
label is shared, take as the second displayed odd label any
other even colour, which exists since 2,4,6 are present.

## The two-odd-colour maximum without the shared requirement

The same endpoint tests show O(3)≤17 and O(4)≤47 without any
assumption about sharing. The matching constructions assign all
odds to a new colour and double a weak partition of length
WS(k−1) on the evens. Here the known values WS(2)=8 and WS(3)=23
are from [Blanchard, Harary and Reis](https://www.emis.de/ft/19362#page=2).
At each maximum, the previously proved shared-colour exclusion
forces an odd-exclusive colour, and the length of the even
subword forces exactly k−1 colours on evens. Hence the same
independent-set classification as for k=5 applies. Exhaustively
testing the one normalized two-colour even seed of length 8
and the three normalized three-colour even seeds of length 23
gives the exact mode counts above.

In fact, for each k in the table, if H(k)<N≤O(k), there is a
unique odd-exclusive label. There is at least one by the
definition of H(k), while floor(N/2)>WS(k−2) implies at least
k−1 even colours and so at most one missing label.

## Reproduce

    bash replay.sh /path/to/drat-trim

This regenerates the formulas, verifies both RUP certificates, and
exhausts the four small censuses without a solver. The checksum
manifest covers the certificate files and the census source.
