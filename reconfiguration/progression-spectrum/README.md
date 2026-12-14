# Longest monochromatic progression inside the known 207 component

The input is the [previously certified closed component](../README.md); the copy of component.json here is byte-identical and permits standalone replay.

This concerns exactly one labelled one-site reconfiguration component,
not every 207-word. Use the previously established component (145
frozen sites, 62 flexible sites) and its reset word W as given in
component.json, colours 0..4. The two published examples themselves
are not representative of every word in the component for this statistic.

Let L be the maximum number of terms in a monochromatic arithmetic
progression of positive step. The spectrum in this component is

    11,12,...,35,37    (36 does not occur).

The least graph distance, and also the least Hamming distance, to W
among words with the specified value is:

    L       11    12..13    14..19   20   21..35   37
    cost     6       5         4      3      1      0

There is a non-nesting effect. Starting at W, a path that reaches L=20
in three steps cannot reach L<=14 on step four; the best fourth step
is 16 and the first possible step with L<=14 is five. Similarly, a
path reaching L=12 in five steps cannot achieve L=11 on step six;
it can on step seven. Thus no sequence of legal edits is simultaneously
optimal at every budget. These are statements about a path from W,
not the diameter of the component.

Write (a,g;k) for the k sites from a at step g. Set
A=(38,4;37), B=(47,4;21), C=(101,4;21). The three are pairwise
disjoint and constant in W. The interval [193,203] is entirely frozen
in colour 3. Directly intersect the established colour domains on
every progression of 36 terms. Only the two consecutive subprogressions
of A are possible, both in colour 0, and both endpoints of A are
frozen to 0. This excludes 36; the same enumeration gives only A
at 37 and no candidate at 38.

For the cost lower bounds, the following lists give disjoint constant
progressions of W; a word with L less than the displayed length must
change a site in each. Each entry gives the start and step.

    12: (134,4), (125,4), (86,4), (47,4), (38,4), (99,2)
    14: (129,4), (94,4), (47,4), (38,4), (101,2)
    21: (101,4), (47,4), (38,4)

At L<=19 one needs at least four changes. Two are needed in B and C
together, and outside both one must hit the first 20 sites of A, the
last 20 sites of A, and (38,8;20). Their common intersection has no
mutable site. For all L<37 at least one change is necessary. The
matching upper bounds are witnessed by witnesses.json. Every
subset of the specified edits, at most 64 subsets per target, gives a
valid weak word by direct triple checking. Thus each edit list in any
order is a shortest path to its target; SAT is not needed for replay.

For the first path obstruction there must be exactly one edit in each
of A,B,C after step three. The single change in A splits 36 unchanged
positions between two runs of length at most 20, hence both at least 16.
No single subsequent edit can hit both. For the second obstruction,
the five disjoint 14-term progressions force exactly two edits in A,
since three of those progressions are outside A. The three resulting
run lengths in A sum to 35, and each is at most 12; two therefore
equal 12. One more edit again cannot hit both. The following ordered
edit lists certify sharpness; the given sequences include the start:

    102:2, 87:2, 125:3, 138:2, 58:2
    L=37,21,21,20,16,14
    82:2, 134:3, 87:2, 141:2, 111:2, 86:3, 138:2
    L=37,25,21,21,16,12,12,11

Replay under Python 3.12, assertions enabled, no external packages:

    sha256sum -c SHA256SUMS
    python3 -B replay.py

