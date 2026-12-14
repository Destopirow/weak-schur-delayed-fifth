# The exact one-hole four-colour weak Schur bound is 107

A weak colouring forbids monochromatic a,b,a+b for positive
distinct a,b. Deleting a site removes every constraint through
it, not just the constraints on its colour.

## A census with the hole variable

Exhaustively colour the numbers 1 through 101 with four
labels, allowing a single omitted site. At each state, if two
unassigned sites are forbidden in all labels, reject; if one is
forbidden in all labels, it consumes the only possible omission
unless it has already been used, in which case reject. When
choosing a free pivot, explore every allowed label up to residual
symmetry and, if not yet used, the option of omitting it. The
next pivot is computed from the partial configuration and does
not distinguish the names of unused colours. Thus for each
colouring up to global label permutation a unique branch
remains. A blocked unassigned vertex must in fact be the
omitted vertex if the remaining partial word is completable.

On assigning a colour to x, mark future sites equal to x+y
or |x−y| for every previously assigned same-colour y.
Whenever such a marked value would repeat a summand, it
equals one of x,y and is already assigned; it is never
tested as a new site. Reflected fixed-width masks give the
same set of nonnegative differences. Every ordinary weak
triple is detected when its last assigned member is attempted.

There is no fully four-coloured 101 prefix; in fact WS(4)=66.
Therefore a weak four-colouring of any larger interval with a
single deletion must have used that deletion by 101.
Continue every valid 101-site configuration one site at a time
through 107, retaining its hole and assigning each new site
every available colour up to residual naming symmetry.

| Length | Orbits with hole 1 | Orbits with hole 4 |
|---:|---:|---:|
| 101 | 68,634,736 | 168,632 |
| 102 | 0 | 249,224 |
| 103 | 0 | 131,792 |
| 104 | 0 | 61,264 |
| 105 | 0 | 28,672 |
| 106 | 0 | 44,864 |
| 107 | 0 | 13,568 |

There are no other hole positions. The count is up to global
permutation of the four colours, not position symmetries.
A separate [fixed-hole census](../fourth-site-gap/README.md)
excludes length 108 with hole 4 and gives the independent
104–107 counts. Every longer colouring would restrict to
one of length 108, with the early hole retained. This proves
the exact unrestricted one-hole maximum. The reference
enumeration used 39,606,492,758 nodes and reached its
completion marker.

## Applying both lifts

Consider any five-colouring of length at least 112. If a colour is
absent from the first 104 sites, they would form a weak four-colouring
of [104], contrary to WS(4)=66. If it occurs just once, delete that
site. The census forces it to be site 4. The ordinary-prefix
fixed-hole lift has exact ceiling 111 for that case, a contradiction.

For a five-colouring of length at least 208, the first 104 even
positions form a copy of the weak Schur triple hypergraph on
[104]. An absent colour is impossible there for the same
reason. If a colour is used just once, its scaled site
is 4 by the census; in the full word its only even site would
then be 8. This is excluded by the independently checked
odd-position refutations in the fixed-hole lift.

## A smaller list for a colour used exactly twice

Let x<y be the two positions of such a colour in a length-208
word. Both lie in the intersection of the two projections above,
so x,y are even and at most 104. The colour occurs in [67] and
in 3·[67], because either set otherwise gives a four-colouring of
[67]. Hence x≤66 and at least one position is divisible by 6.
If y≥102, the colour has only site x in [101]. Deleting x gives
a 101-site one-hole word, so x lies in {1,4}. Since x is even,
x=4, and the divisibility condition forces y=102 rather than 104.

There are 595 pairs satisfying these tests. The earlier
[165-site projection theorem](../../reconfiguration/single-block/README.md)
forces every colour to occur in W, removing 68 pairs with both
positions outside W. The remaining 527 are listed explicitly.
Other necessary conditions are not claimed to be exhausted.

Classical background: [Eliahou et al., Weak Schur numbers and the search
for G. W. Walker’s lost partitions](https://doi.org/10.1016/j.camwa.2011.11.006).
