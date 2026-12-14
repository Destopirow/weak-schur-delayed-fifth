# Exact repair horizons after deleting one colour and one site

A weak colouring forbids monochromatic positive distinct-addend
triples a,b,a+b. Let w be such a five-colouring through N≥104.
Fix a colour c and a hole g among the first 104 sites. Form a
weak word v on [104] minus g with the four labels other than c.
We ask that v disagree with w at at most k indices i such that
i is not g and w(i) is not c. Indices originally carrying the
erased label c may be assigned any of the other labels for free.
The hole may originally have had any label.

**Theorem.** The largest N that admits such a pair (w,v) is
119 for k=0 and 127 for k=1.

By the [one-hole census](../any-single-gap/README.md), necessarily
g=4. Call the erased label 4 and simultaneously rename the four
retained labels in numerical first-appearance order in v. This
renaming leaves the change count invariant. Every possible v
then belongs to one of the four known [fourth-site bins](../fourth-site-gap/README.md).
Use each bin's marginal site domains; it is not necessary to
assume that every combination of marginal choices is possible.

## Necessary Boolean formulas for the upper bounds

For each bin and each endpoint (120 for k=0 and 128 for k=1),
introduce site–colour variables for both words. In v impose
bin domains, exactly one label at every non-hole site, and
every weak triple on its domain. In w require at least one
label at each site, and include every weak triple for the
represented labels. At-most-one rows for w are not needed for
the upper bound: every genuine w gives a one-label assignment.
The original label of the omitted site 4 is unconstrained.

A nonerased choice w(i)=r, with i≠4, forces v(i)=r or a
Boolean change bit at i. If r is absent from the bin domain,
the equality option is false. Bound the total number of change
bits by k. For k=0, restrict the domain of w(i) in advance to the
bin's other labels together with the erased label, and omit
change bits. In all cases a real admissible pair satisfies the
necessary formula for its bin, by setting a bit exactly at each
changed nonerased site.

Each of the eight formulas is unsatisfiable. The four clause
counts at N=120 are 5,271, 4,460, 4,510, and 4,695; at N=128 they
are 21,382, 21,118, 21,129 and 21,181. A separate builder enumerates
explicit triples and exactly reconstructs the clause multisets.
All eight refutations were independently checked using only
reverse unit propagation. These endpoint exclusions apply
to every larger N by taking its prefix, since the repair
hypothesis only concerns the first 104 positions.

## Lower witnesses

The [119 witness log](reference/repaint-x-119) contains several
admissible pairs with zero changes. The [127 witness log](reference/repaint-x-binary1)
contains an admissible pair whose only charged change is at
site 100. Direct verification checks the distinct-addend
condition separately in w and v and computes the charged
change set. The omitted site is 4 in both cases, but it need
not be coloured with the erased label in w.

Thus every length-208 weak five-colouring, after erasing one
chosen colour on its first 104 sites and deleting any one
site there, requires at least two further changes to other
colours if it can be repaired to a four-colouring at all.
No limit on the size of the erased colour class is assumed.
