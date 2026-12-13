# First perfect old-colour matching on ten three-shift starts

A computational note on the five-colour **weak Schur number WS(5)**, by 德谬蕾 and Astra.

## Theorem

In a weakly sum-free five-colouring of [1,N], let ten starts X support three monochromatic translates X, X+a, X+b in different colours, with 0<a<b. A pair x<y in X is *old* if the colour of y−x is one of those three colours. The least N for which the old graph on the ten starts has a perfect matching is **80**. At N=80 the only shifts and starts admitting such a matching are

    (a,b) = (7,33)
    X = {7,11,13,16,17,22,26,32,41,47}

The matching is {(7,47),(11,22),(13,26),(16,32),(17,41)}. There are **301,861,160** colourings of [1,80] with such a perfect matching, up to global colour permutation. This counts colourings with the stated property, not all weak Schur colourings of [1,80], and does not change the bounds on WS(5).

## Exhaustive reduction and check

1. Suppose d=y−x has the colour of the translate by s∈{0,a,b}. The two start values x+s,y+s already have that colour. From (x+s)+d=y+s, weak sum-freeness implies d=x+s; hence y=2x+s. Conversely, if d lies on a translate whose shift is not y−2x, the geometry is impossible.
2. For each of the 2,415 choices 1≤a<b≤70 (ten positive starts require max(X)≥10), list edges (x,2x+s) fitting [1,80] after translation by b. Build all cliques of five edges, rejecting repeated starts, collisions between translates of different colours, and the incompatible old differences just described. These tests are necessary for every valid geometry and hereditary when adding starts. The algorithm does not require the old graph to have only five edges. There are 718 surviving match records.
3. Every positive difference that lies outside the union of the three translates **must** have one of the two remaining colours: otherwise the argument in step 1 would put it inside the corresponding translate. Restrict to these unpinned differences and test their two-colourability against all weak sums entirely among them. Exactly two geometric cases survive, recorded in [candidates.txt](candidates.txt).
4. In each case consider the smallest interval containing all translated points. Fix the translate colours to 2,3,4 in shift order and give the smallest unpinned difference colour 0 to break the one remaining colour-swap symmetry. Enumerate exact completions with propagation and branching on the remaining colour domains. The case (a,b)=(4,9) has minimum length 77 and no completion, so it remains excluded for larger intervals by restriction. The case (7,33) needs length 80 and has 301,861,160 completions. A [witness](witness.txt) verifies attainability. The unique geometry forces the same three translate colours in every counted partition, and there is an unpinned difference to fix the last swap, so the normalization gives exactly one representative per colour-permutation orbit.

The two counter implementations differ: [first80.py](first80.py) uses repeated global passes and smallest-domain branching, and [count.cc](count.cc) uses a queued local update and incidence-based branching. When no weak-sum constraint has a colour still common to all three domains, every remaining independent choice is valid and the number of leaves is the product of domain sizes. There is no SAT solver dependency.

## How far the earliest geometry can extend

Keeping those same three translates at their original absolute positions is possible up to length **121**, with **26,720** colourings up to relabeling. No such colouring exists at length 122, so the earliest geometry cannot appear at those positions in any length-207 or hypothetical length-208 colouring. This does not exclude a shifted, dilated, or different geometry.

[Independent Python verifier](extension.py) and [121-element witness](witness121.txt):

    python3 extension.py

Colours of the original translates and of the smallest fresh difference remain normalized exactly as above. The verifier imposes all triples of the enlarged interval, propagates forced exclusions, branches on every remaining feasible colour at a selected site, and counts directly. It matches the separately implemented C++ search. Its output is 26,720 completions at 121 and zero at 122.

## Replay

    bash replay.sh
    python3 first80.py candidates.txt       # slower independent count
    python3 independent.py                # independent sorted-key geometry and count

Needs standard Python 3 and a C++17 compiler. The first command regenerates all geometry, filters it, counts both cases with the C++ verifier, and directly checks every weak sum in the witness.

Related: [classification when there is no large old matching](../matching-two/README.md) and [exclusion of matching size three](../matching-three-643/README.md). For context on weak Schur colourings, see [Eliahou et al.](https://doi.org/10.1016/j.camwa.2011.11.006), [Rowley](https://sites.google.com/view/fredrowley/maths-papers), and [Vicenzi](https://arxiv.org/abs/2611.22032). This note addresses a different, constrained question from the unrestricted WS(5) problem.
