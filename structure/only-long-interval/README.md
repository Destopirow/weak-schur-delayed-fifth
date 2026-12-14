# Three short gap tests and the surviving long progression in [208]

A weak five-word requires no equal-coloured triple x<y, x+y=z.
All positions are positive and one-based; an arithmetic progression has
positive integral step. Only existence conditional on a word is asserted.
The result does not establish that [208] is colourable or uncolourable.

**Statement.** On [N], N≥197, a 61-term monochromatic consecutive interval
can only be [60,120]. In particular a longer monochromatic interval is
impossible. On [208], step 2 gives at most 59 terms, step 3 at most 60.
All larger steps give at most 52. Hence any 61-term monochromatic progression
on [208] would have to be [60,120].

Inputs: the established M(62)=196 (all five colours occur in the first
62 positions when N≥197), J(4)=60, WS(4)=66, and the separate theorem that
each colour occurs at least twice among the 104 even positions of a
208-word. The last input is needed only for the odd progression argument.
J(4) says in particular that if W has length 60 and is weak on four
letters, there is no length 61 word V on those four letters where
V_i=V_j for i<j implies V_i≠W_(j-i). So if c is missing from positions
1..60, no consecutive 61-term block starting at a site >60 can miss c:
use W=χ(1..60), V the block. Its lower site in each pair is larger than
the lag, so the distinct-addend convention is respected.

## Small gap tests

Each of [74] minus 61, [74] minus 62 and [104] minus {60,61} is not
weakly four-colourable. Plain exhaustive checks below on the actual
induced sets; no mask catalogue, large H12 or B33 search enters here.

## Consecutive case

Write [a,a+60] for a monochromatic interval, of colour c. Necessarily
a≥60 by the sum of the first two sites. Suppose a≥61. Every difference
1..60 of two members has the old palette, because its lower member
is ≥61 and cannot equal the difference. Thus let d be the least c
site. By M(62), d=61 or 62. If a=61 or 62, the sums of distinct pairs
in the block cover [2a+1,2a+119]. The first 61 of these sites fit [197]
and avoid c, contradicting J(4). Therefore a≥63>d. Now [a+d,a+d+60]
avoids c wherever it fits. By J(4), a+d+60>N, thus a≥138−d.
If a>2d then [a−d,a−d+60] is another forbidden old block, as all these
differences exceed d. Otherwise the same differences avoid c except
possibly d itself, and begin at a−d≤d. Extending the initial old run
1..d−1 by these differences shows that [a+60−d] minus d is four-coloured.
But a+60−d≥198−2d≥74, contradicting the small gap tests. Thus a=60.
A 62-term interval would contain two different 61-term intervals.

## Step two

An all-even progression divides by 2 to an interval in [104], so has at
most 53 terms by the first-pair sum. For an odd progression suppose
the odd indices [s,t], t=s+59, s≤45, have colour c (index i denotes
the site 2i−1). Let E={k∈[104]:χ(2k)=c}. Odd differences rule out
k=1..59 and odd sums rule out k=2s..2t−2; the latter reaches 104.
Thus E⊆[60,2s−1], and |E|≥2. In particular s≥31. If s=31, E={60,61},
contradicting the [104] gap test on the even subword. If s>31, M(62)
gives an early odd site of c at index r≤31<s. Its differences and sums
with the entire progression additionally rule out
[s−r,t−r] and [s+r−1,t+r−1].
The first begins at or below 60; the second ends at or above 2s−1.
The gap between them has length at most max(0,2r−61)≤1, impossible.

## Step three

Suppose χ(a+3j)=c for j=0..60. A multiple-of-three start would give
a 61-term interval in [69] by division, impossible. Otherwise none
of 3,6,...,180 has colour c, by differences in the progression. By
WS(4)=66 some 3q≤201 has colour c. Put W_i=χ(3i), i=1..60,
V_(j+1)=χ(|3q−a−3j|). All 61 absolute values are positive sites in
[208] and avoid c: each is a difference of two c sites, neither of which
can coincide with that difference (the progression sites are nonzero
modulo 3). They are distinct since 3 does not divide 2a. For indices
at spacing i, the absolute values have sum or difference 3i. In the
difference case neither lower term can be 3i, again modulo 3. These
are exactly the forbidden lag coincidences in J(4), a contradiction.

## Reproduction

The standalone C++17 program uses a 128-bit mask of free sites. For
each colour store assigned sites A, their reflection R at index 127−x
and already forbidden sites B. On adding x, the only new exclusions
involving a second assigned y of this colour are x+y and |x−y|.
Shifts A<<x, A>>x and R>>(127−x) give them, with overflow beyond
the tested interval deliberately truncated. A zero or repeated position
cannot be queried later since it is not free. A free site forbidden in
all four labels kills the node. Pivot heuristics including parity balance
do not remove children. Branch on every legal existing label and one
as-yet unused name; unused names have identical domains and are
interchangeable. Only result=0 after full exhaustion proves an exclusion;
−1 is a cap, 1 a direct witness. Assertions must remain enabled.

```
g++ -O3 -std=c++17 -march=native -fsanitize=signed-integer-overflow -fno-sanitize-recover=all apcrit.cc -o apcrit
./apcrit 74 1500000000 62
./apcrit 74 1500000000 61
./apcrit 104 850000000 60 61
```

Reference leaves plus internal nodes: 358,320,585; 358,790,530;
361,964,440. See apcrit74.log and apcrit-even.log.

## Independent induced-hypergraph replay

The checker `induced-check.cc` explicitly enumerates every weak triple of
the actual allowed set and records its third site for each of the three
possible pairs. It never uses bit-shift sums or differences to generate
forbidden triples. It then performs independent symmetry-aware traversal
with the same deterministic pivot ordering. All three leaf counts agree
with the primary verifier.

```sh
g++ -O3 -std=c++17 -march=native -fsanitize=undefined -fno-sanitize-recover=all induced-check.cc -o induced-check
./induced-check 74 3000000000 61
./induced-check 74 3000000000 62
./induced-check 104 3000000000 60 61
```

These are structural restrictions for WS(5), not an improvement on
207 ≤ WS(5) ≤ 641. No claim is made that [60,120] is attainable as a
monochromatic block in a weak five-colouring of [208].

The prerequisite M(62) is recorded in the same repository under
[Progression thresholds](../progression-thresholds/README.md).
The even-site multiplicity comes from the
[arbitrary one-gap theorem](../any-single-gap/README.md).
