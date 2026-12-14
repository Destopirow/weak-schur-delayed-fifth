# Sharp bounded witnesses for amalgamating weakly sum-free sets

Let B and C be finite weakly sum-free sets of positive integers, and let k be a nonnegative integer. Suppose that for every deletion H⊆B of size at most k, the union (B\H)∪C contains a weak triple x<y, x+y=z. There is a subset C′⊆C with the same obstructing property and size at most

    M(k) = max(2(k+1), binomial(k+2,2)).

For every k, no smaller uniform bound is possible. This is an obstruction theorem about two sets and a deletion budget, not a global value of a weak Schur number.

## Upper bound

For each weak triple T in B∪C, put e=T\C. Since both sets are weakly sum-free, e lies in B\C and has size one or two. A deletion can repair the union exactly when it hits every such e. Points of B∩C are never useful deletions. Among these distinct edges take an inclusion-minimal subfamily whose transversal number exceeds k; it exists by finiteness.

For each edge e of this subfamily there is a set H_e of at most k points hitting all other edges. Necessarily H_e is disjoint from e, since otherwise it would hit the whole subfamily. For a uniformly random ordering of the points, the event that every element of e precedes every element of H_e has probability 1/binomial(|e|+|H_e|,|e|). No two events can occur together: for distinct e,f, choose x∈e∩H_f and y∈f∩H_e. They are distinct; the two events require x<y and y<x in the ordering. Consequently, with q singleton edges and r two-point edges, the [Bollobás set-pairs inequality](https://doi.org/10.1007/BF01904851) in this form gives

    q/(k+1) + r/binomial(k+2,2) ≤ 1.

For every edge e in the subfamily keep the C-part of one representative triple T with T\C=e. Their union C′ has size at most 2q+r≤M(k). Since T\C′=e for every chosen triple, no deletion of at most k points repairs the new union.

## Sharpness

Use distinct powers of 10. Sums of two of the numbers constructed below never produce a carry, and the digit sums separate possible triple types.

- To force a witness of size binomial(k+2,2), let B consist of k+2 different powers of 10, and let C consist of all two-element sums from B. Each obstruction edge is a different pair in B. The complete graph on k+2 vertices has vertex-cover number k+1. Removing any element of C erases exactly one edge, and the k vertices other than its two endpoints then cover every remaining edge.
- To force a witness of size 2(k+1), let C consist of 2(k+1) different powers of 10, partitioned into disjoint pairs, and let B consist of the sum of each chosen pair. The only obstruction edges are the k+1 distinct singleton sums. Removing any element of C erases its corresponding singleton edge, after which the k surviving singleton sums can all be deleted.

In each construction, elements have digit sum one or two, and a sum can remain in B∪C only if both summands have digit sum one. Uniqueness of decimal expansion then gives exactly the specified triples, and shows that B and C are weakly sum-free separately. Taking the construction matching the larger term gives sharpness.

For the explicit B in [the 207-site census](README.md), taking k=2 yields a strict improvement from the uniform six-point bound to a complete list of obstructions with at most four points. This application alone does not settle whether a 208-site weak five-colouring exists.
