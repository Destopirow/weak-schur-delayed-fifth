# A one-block recognizer for a 207 component; a forbidden 208 projection

Use the 0-based colour labels and positive 1-based sites of `out/component.json` (Rowley alignment). Write F_i for the frozen positions of label i, B=F_1. No classification of all 207 words is assumed. A weak triple always means x<y, x+y=z, all three in the indicated set.
Define

- Q={2,52,57,171,176,179,180}, D=B∪Q (42 sites);
- W=[207]\\D (165 sites), U=W∪{208};
- K={6,10,14,18,36,40,41,44,48,53,60,65,69,73,155,156,167,172,183,187,188}.

The four F_i for i≠1 are given in order 0,2,3,4 in `out/onebit-4.in`; B is listed in `src/oneblock.py`. Directly checking triples shows that D is weak sum-free, each u in U completes a triple with two sites of B, and even K⊂B suffices in place of B.

## The search lemma (accept only a completed result 0 in logs/onebalanced-207)
**Every weak four-colouring of W makes F_0,F_2,F_3,F_4 monochromatic, with four distinct labels.** This concerns the induced triple hypergraph, with no restrictions on sites outside W.

The exhaustive verifier uses a 256-bit set for each colour's current possible sites, mandatory processed sites A, and the reversal R of A (y↦255−y). All possibilities start as W. A queue contains forced singletons not yet processed. When processing a singleton x of colour c, for all already processed y of c we must prohibit c at x+y and |x−y|, excepting equal-addend cases. Thus intersect D[c] with the union of A[c]<<x, A[c]>>x, R[c]>>(255−x) to find deletions. Exclude x itself (if y=2x); if even x has y=x/2 already processed with c, exclude x/2. This last exclusion cannot suppress a genuine contradiction in a reachable state: another witness for this same target would be 3x/2 with c, but the two already processed sites x/2,3x/2 then prohibit x directly by their difference. A forbidden singleton causes failure; any new singleton is queued. At a full assignment any monochromatic triple a<b<a+b would have been detected upon processing its second processed member, so terminal candidates are legal, also verified explicitly by the program. A propagated node is discarded without further work if all four groups are already assigned, monochromatic and distinctly coloured. This discard is exactly the success conclusion of the lemma, not an a priori assumption for any unassigned site.

The branch pivot is an arbitrary unassigned site, using parity balancing, small domains and impact scoring for speed only. K=11 in the command controls only the number of candidate pivots scored in the selected pool, not colours or descendants. For that pivot try every possible already used label and a single representative of the still unused labels (they are equivalent by permutation: only a used colour can be removed at an unassigned site by propagation; the lemma is invariant under permuting names). All arguments after the loop cap are zero/no additional pins. Output result 1 is a checked counterexample, −1 an inconclusive node limit, 0 an exhausted search.

## Consequences of the lemma

1. For a valid five-word on [207] the following are equivalent:
   * after relabelling, it agrees with all 145 frozen sites, i.e. belongs to the specified component up to colour names;
   * B is monochromatic;
   * K is monochromatic;
   * W uses at most four labels.

The first three implications ending at the fourth are immediate by inclusion and pair blocking. For the converse, name the four labels on W according to the lemma and call the spare label 1. On all 207 sites enforce the four groups by singleton propagation. This fixes 30 of B to 1. The only remaining alternatives at (40,48,160,184,188) are (4,4,0,4,4) respectively, and trying each of these separately contradicts propagation (`src/oneblock_count.py`). Thus B also has its specified colour. This uses no restriction on Q. Identification with the known component uses the previous result on the full frozen map.

2. Every possible weak five-word on [208] must already use **all five** labels on W, and in particular must split K. Otherwise the preceding implication makes the five pairs (1,207),(36,172),(17,191),(12,196),(39,169) monochromatic in the five distinct labels, leaving no label for 208. This is a necessary condition, not a global exclusion.

3. W has weak chromatic number 4; U has weak chromatic number 5. Existence on W follows by restricting the reference 207 word, and U may give 208 a new colour. The lemma requires all four labels and the four frozen pairs not using colour 1 rule out extension in any of the four. There is no claim of vertex-criticality. Setting D entirely to 1 gives a bijection between four-words on W with prescribed group names and valid five-words on [207] with those names and D identically 1. Indeed D is weak sum-free and W avoids 1; in the reverse direction the pairs in B forbid 1 on all W. Counting gives 434,593,817,406 per assignment of the four names, 10,430,251,617,744 in total with four labels. For the direct count enforce D and the four groups, propagate singletons, represent remaining triple conditions by residual forbidden monochromatic edges, then sum disjoint branches and multiply sizes on isolated variables, as in `component.py`.

4. Call H⊆D a pair cover if every site of W completes a weak triple with two of H. Any such H, when monochromatic in a valid five-word, forces the same outcome on [207] and excludes [208]. There are 480,186,750 pair covers in D, 273,195 inclusion-minimal. Minimum size 21 occurs 105 times; **among subsets of B the minimum is attained only by K**, with 420,947 covers and 3,035 inclusion-minimal of all sizes there. The claimed sharpness concerns only direct pair coverage of W, not all possible logical triggers. To count, keep the family of pairs for each required site. Track mandatory and possible subsets, rejecting if any site lacks a possible pair and forcing the intersection of all its possible pairs. Otherwise split on membership of an undecided position. Once the mandatory subset covers every site, all supersets in this branch count via binomial coefficients; only the mandatory subset itself can be inclusion-minimal, tested by each single removal. `logs/forceset-*-207` give rows size, count, inclusion-minimal count, one example when applicable; the analogous 208 files ask to cover U, a potentially stronger condition.

5. On all 207 words with one of the above recognizers in B positive, align names by the frozen map. Every site of Q has colour 1 or 2. The possible off-1 sets in Q are precisely the 54 independent sets of the graph with edges (2,176),(52,176),(171,179),(176,180). Their frequencies by size 0…5 are 434593817406, 1717842648058, 2553725618604, 1814729073254, 657261065278, 113085789264. Full table in `out/oneq.tsv`, bit 0 corresponding to the first of Q in increasing order. For any pair cover H in D, count words making H monochromatic by summing rows whose off-1 set avoids H, then multiplying by 120 for all names. Indeed |H|≥21>|Q|, so H meets B and must have colour 1 after alignment. The optional refinement uses previously verified exact domains and normal form of the component. Fix (192,204) over its four possible pairs; reject conflicts. Each other mutable variable has one safe value never in an active edge and its remaining choices are drawn from {2,3}; these properties are asserted. Recurse on a site within an active forbidden edge, trying all allowed alternatives or the safe choice, deleting newly forbidden singleton values; when no active constraint remains, multiply independent domain sizes away from Q and distribute over all free Q submasks. All counts are nonnegative, checked with signed overflow trapping; total 7,291,238,011,864.

## Reproduction

Use the [replay instructions](README.md), which include independent checks
of all four minimum-cover count and lower-bound certificates. The
main recognition theorem needs only the standalone exhaustive checker
and the direct triple implications. It does not require a SAT solver.

The source's heuristic branch scores can affect running time, not the
set of colourings covered. The four-colour computation was independently
rebuilt and replayed with matching node and prune counts. Separate
explicit triple lists independently confirmed all five final forced
cases and the direct-cover implication.
