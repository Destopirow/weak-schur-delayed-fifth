# No monochromatic 60-term progression at lengths 207 through 236

**Theorem.** The following deductions use the established
M(62)=196, WS(4)=66, the verified PUNCTURE one-hole classification
(at 102 the hole must be 4), the Late test and signed-track principle
in [the earlier AP61 proof](https://github.com/Destopirow/weak-schur-delayed-fifth/blob/55807521390cc7496353e501d673966571e15faa/structure/ap61-global/AP61.md), and W58/V61. No claim of attainment of 59 is made. As in
[the earlier AP61 proof](https://github.com/Destopirow/weak-schur-delayed-fifth/blob/55807521390cc7496353e501d673966571e15faa/structure/ap61-global/AP61.md), c denotes the proposed progression colour; old means not c.

## Consecutive, all N≥197

By Section 1 of [the earlier AP61 proof](https://github.com/Destopirow/weak-schur-delayed-fifth/blob/55807521390cc7496353e501d673966571e15faa/structure/ap61-global/AP61.md) the only possibility is [59,118]. The sharp
diagonal bound in W58.md permits this only through N=178.

## Step 2, all N≥197

For an all-even progression write A=2[s,s+59]. The first-pair sum
implies s≥59, and differences make the first 58 even sites old. Thus
x=min{j:χ(j)=c} is odd and at most 61 by M(62). In the odd row every
61 consecutive old sites (spacing 2) are forbidden by W58/V61.

If 3≤x≤59 and x<s, A−x consists of 60 old odd sites, since 2x is
below A. The next odd site, 2s+120−x, lies in [N] and is the sum of
x and 2(s+60−x) in A, hence is old too, impossible. If x=1, the old
run A−1 forces its predecessor 2s−3 to have colour c. Its sum with each
odd z=3,5,...,101 belongs to A, with distinct summands since 2s−3≥115.
Then [102] has just one c, at 1, excluded by PUNCTURE. If x≥s, its
sum with every larger odd z≤101 belongs to A. Again [102] has just
one c, this time at 59 or 61. Finally if x=61<s, the old run A−61
forces its predecessor 2s−63 to have colour c. Its sums with all odd
z=63,...,73 belong to A. Only z=2s−63 can be an exception, leaving
at most two c sites in [73], both late, contrary to Late.

For an odd progression write its odd indices as [s,s+59] (odd site
2i−1 has index i). Even sites have indices j for site 2j. Even indices
1,...,59 are old by differences. Sums force old indices 2s,...,2s+116
where present. If s≤31 this covers [73] except at most two late holes,
impossible. Otherwise take an early c site 2r−1 with r≤31 by M(62).
Its differences and sums with the progression force old even indices

    [s−r,s−r+59], [s+r−1,s+r+58], with sums truncated at floor(N/2).

If s−r≤60, the first interval joins [59]; the second leaves at most
one gap, and they reach beyond 73, impossible. If s−r>60, PUNCTURE
gives a second c site among [102] (even sites there are old, so the
exceptional singleton at 4 is impossible). It has odd index r'≤51<s.
The two difference intervals of length 60 overlap with distinct starts
and their union reaches beyond 73. If the union starts at ≤60 this
gives a four-word on the first 67 even indices. Otherwise an old
61-window there violates W58/V61 since its lower index exceeds every
tested lag. Both alternatives are impossible.

## Non-self-opposite residues, N≥69d

**Late69.** The same exhaustive verifier as Late, now run as
`./late 69 60 1 1100000000`, excludes a weak four-colouring of [69]
with at most one deletion in [60,69]; result 0, 369,415,249 visits.

Suppose A=a+d[0,59] has colour c and d does not divide 2a.
All d-multiples of indices 1 through 59 are old. Suppose q=kd with
60≤k≤69 has colour c. Then |a+dj−q|, j=0,...,59, is an old signed
track of length 60. Indeed none of its differences can be an equal
summand exception by d not dividing 2a. The next site

    z=|a+60d−q|

is positive and at most max(a,9d)≤N. It must have colour c by
W59/V61. If q<a+60d, subtract z from the members of A; otherwise
add z to them. This gives old multiples with all positive indices in
[k−60,k−1]. In the first case the differences cannot coincide with
the lower nonmultiple; in the second case the summands have distinct
residues a and −a. Thus all positive multiple indices below k are old.
There is at most one c among the first 69 multiple indices, contrary
to Late69.

## Consequence

At 207≤N≤236 steps 1 and 2 are covered above. Step 3 starting at a
multiple of 3 would require a≥177 and N≥354 by the first-pair sum;
all other starts are covered by the 69d argument. A 60-term progression
of step ≥4 already needs N≥237. Hence at these N every monochromatic
progression has at most 59 terms. This does not assert that a 208-word
exists or that 59 terms can occur.
