# At most one exceptional ten-point packet at an endpoint

Let the positive differences of a finite set of integers receive three colours, with no monochromatic sum of two distinct positive differences equal to a third. An endpoint exceptional packet is a colour class of ten distances from the same extreme point of the set, of one of the shapes

    E1 = {9,10,11,12,13,14,15,16,17,18}
    E2 = {9,10,12,13,14,15,16,17,18,20}

up to a positive dilation. The [endpoint classification](../README.md) requires that the two remaining colours on the internal positive differences have palettes A={1,2,4,8} (also 11 for E2) and B={3,5,6,7}, dilated by the same factor. The other internal distances have the packet colour.

**No endpoint can have two exceptional packets of different colours, regardless of diameter.** The proof first gets a crossing arithmetic progression without using the common endpoint. It then rules out the finite set of ratios at a common endpoint.

## The crossing progression lemma

Consider two disjoint scaled and translated exceptional blocks of different old colours with their respective internal palettes. Assume there is no three-term arithmetic progression crossing the blocks. For an outside point, two connections to points of one block with the same colour cannot use that same colour on the internal difference: the resulting same-colour triangle would have three distinct distances, with the largest equal to the sum of the other two.

Thus the points reached by either fresh colour cannot have an internal difference in its own palette. Check the four- and five-point subsets of each block. Neither fresh colour can reach five points. The only four-point set avoiding A is {9,12,15,18}. The only four-point set avoiding B is {9,10,18,20} in E2; there is no such four-point set in E1. Whichever four-point set is taken, no three of the unused points avoid the other fresh palette. Hence at most six connections use the fresh colours together, and at least four use the old colour.

Index the cross-connections in a 10-by-10 matrix with rows in the first block and columns in the second. Count the first block's old colour. Each column has at least four entries of that colour, while each row has at most four because it is fresh to the second block. Equality forces four in every row and column. The positions of those four in a row are uniquely specified by the relevant fresh palette in the second block. All rows then occupy the same four columns, a contradiction. The union of the blocks must contain a crossing three-term progression.

## Common endpoint: finite verification

Normalize the common endpoint to 0 and let the packets have scales u,v>0. Among the twenty symbolic packet sites, a crossing progression has two sites from one packet and one from the other. The midpoint equation gives a nonzero linear relation between u and v, fixing their ratio. The verifier enumerates every such equation, keeps its positive scale ratios, discards ratios for which the packet positions overlap, and checks every weak-sum constraint on the full difference set at each remaining ratio. It tries all four ways of assigning the two fresh palettes within the two blocks. Each finite colour problem is checked by exact domain propagation and complete branching.

| Pair of templates | Positive crossing ratios | Nonoverlapping cases | Valid cases |
| --- | ---: | ---: | ---: |
| E1, E1 | 447 | 362 | 0 |
| E1, E2 | 464 | 383 | 0 |
| E2, E2 | 477 | 402 | 0 |

    sha256sum -c SHA256SUMS
    python3 crossap.py    # crossing progression lemma and numerical cases
    python3 verify.py     # independent broader signed-form enumeration

The second checker also handles symbolic general position directly. It keeps the weak-sum constraints forced by signed linear forms in u and v. Any specialization making a displayed distance zero or identifying two absolute distances in a triple is checked numerically; the broader case sets contain 402, 414 and 426 nonoverlapping ratios, respectively. Neither replay requires a SAT solver.

This is a reduction for studying unrestricted three-coloured 30-point difference sets. It neither rules out all those sets nor changes the bounds on WS(5).

## A stronger capacity bound against any large different-colour set

Let X be one exceptional block with old colour A. Let Y be a disjoint set of positive integers, all of colour B≠A, such that one weak three-colouring is defined on Y and on every positive difference of X∪Y, with the stated palette on the internal differences of X. **If there is no crossing three-term arithmetic progression, then |Y|≤8.** In particular, at a common endpoint an exceptional packet must have a crossing progression with either other monochromatic distance group of size at least nine.

For a fixed x∈X, let Y_x be the subset of Y whose connections to x have colour A. The absence of a crossing progression makes every positive difference in Y_x use one of the other two colours B,C. To see that |Y_x|≤4, take its least point a. At most one other point has a B difference from a: it must be 2a because all points themselves have colour B. The rest have C differences from a. If the least of the latter is b, any further point z in that group is either 2b (if z−b is B) or 2b−a (if z−b is C). Both cannot occur: their positive difference a has colour B and the two B points are not a doubling pair. Thus the group with C differences from a has size at most two, and the total is at most four.

For each y∈Y, the connections to X again obey the palette constraints from the crossing progression lemma. A direct enumeration of all 3^10 assignments shows that at least four of the eight positions 10,…,17 have colour A in E1, and at least three of the six positions 12,…,17 have colour A in E2. Double-counting the A connections on just this middle region gives respectively 4|Y|≤8·4 or 3|Y|≤6·4.

    python3 capacity.py
