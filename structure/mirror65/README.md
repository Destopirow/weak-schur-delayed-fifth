# Four-letter mirror exclusion at orders 65 and 66

The exact result below concerns orders 65 and 66. It makes no assertion at order 59 and does not improve the numerical bounds on WS(5).

Let W be a weak four-colouring on [m]. Let V be a word of length v over the same palette, with no equalities W_{j−i}=V_i=V_j at i<j and j−i≤m. An old name k is mirrored if some pair i<j with i+j=v+1 has V_i=V_j=k. Define μ₄(m) as the maximum v for which such a W,V exist with some name not mirrored.

**Theorem.** μ₄(65)=μ₄(66)=59. Equivalently every length-60 compatible V at these orders has a monochromatic mirrored pair in each of the four labels. The previously verified [W59/V61 exclusion](../exact-distance59/README.md) excludes v≥61 by truncating both rows. The order-66 lower witness for J₄ from [the pinned lower-witness verifier](../exact-distance59/verify_lower.py), truncated to its first 59 symbols in V, has no mirrored pair in label 0. Truncate W to get the order-65 case.

**One-vertex induced weak-Schur obstruction.** Put w_j=5j for j=1..65, v_i=|5(i−30)+1| for i=1..60, D=7, and S={w_j} ∪ {v_i} ∪ {D}. The 126 vertices have exactly 2,824 induced distinct-summand triples:

* w_x,w_y,w_{x+y} with x<y, x+y≤65;
* v_i,v_j,w_{j−i} with i<j;
* v_i,v_{61−i},D for 1≤i≤30.

The first type is immediate, the second follows by signed subtraction and the third by signed addition (the latter signed sum is 7). Residues 0,±1,2 modulo 5 exclude unexpected types, and the code independently compares every explicit triple with the claimed list. Absolute values are distinct, and no intended edge collapses to equal summands. Consequently a four-colouring of S is exactly a missing-mirror counterexample, with the missing colour assigned to D. Removing D leaves chromatic number 4 by the length-60 witness and the 65-site W row; adding D raises it to exactly 5: four colours are excluded by the new tests and a fresh colour on D supplies the upper bound. In any weak five-word on [325], all five labels thus occur on S.

**General signed-track consequence.** Suppose in a weak five-word h,2h,...,65h are old (avoid c), and all 60 sites |r+h(t+i)|, i=1..60, are old, with a non-self-opposite residue (h does not divide 2r). Whenever Y=|2r+h(2t+61)| is a site of the word and is distinct from all 60 track sites, Y must have colour c. Indeed it is the sum or difference of each mirrored pair, and all four old labels occur on such pairs. Distinctness is automatic if h does not divide 3r; do not omit the repeated-addend proviso otherwise.

**Check.** Normalize names by first appearance on the W row. The certified 574,939 canonical W65 words fall into seven prefix groups, whose position-wise support masks are at https://github.com/Destopirow/weak-schur-delayed-fifth/blob/440768cb280cb4aba209155c297cfe7c1e2025b6/parity/delayed-fifth-even/data/groups65.txt . In each group allow every supported label at each w_j and fix D to each of the four labels. The old-vertex search is identical to the public-input refinement 1/step-3 induction: assigning x in a colour already at C with reverse R[n−z]=C[z] forbids C<<x, C>>x, R>>(n−x) on free vertices only. Choose a singleton if possible, then prioritize V, then smaller domains. All choices at that site are explored. A budget failure is not a refutation. The 28 tests are all negative; rows below are group and node counts per missing letter:

    0 235626 123297 92547 530
    1 634015 226979 136935 897
    2 39770 19430 646 353
    3 90212 40300 757 408
    4 117125 45164 993 370
    5 71200 26108 794 469
    6 171293 64682 1075 529

The sum is 2,142,504, max 634,015. The replay needs the pinned support catalogue only; no SAT solver is required.

## Smaller, preferable realization on [195]

For presentation one can bring the same obstruction inside [195]. Put w_j=3j, v_i=8+3(i−1), D=193. The two rows are distinct and monochromaticity constraints between them are exactly the lag triples, since V is in residue 2 modulo 3. All V–V sums are in residue 1, and the only included site of this residue is 193; v_i+v_j=193 iff i+j=61. The possible D+V sums into W exceed 195 since 193+8=201. Thus the 126-vertex, 2,824-triple graph is isomorphic to the order-65 mirror graph. The weak chromatic number of 3[65] ∪ (8+3[0,59]) is exactly 4, and rises to 5 on adding 193. A direct comparison of the labeled integer triples, included in both verifiers, checks the isomorphism. The order-65 solver can retain its old embedding as the algorithmic coordinate order; no new search is needed.

### Three-colour comparison

μ₃(m)=20 at m=9 and 17 throughout 10≤m≤23. At m=9 the two length-21 words both mirror all labels, while W='001011102', V='02101212220222121012' at length 20 mirrors only 2. At m=10..21 all length-18 words mirror all labels by [the truncated three-colour note](../truncated-three-mirror/README.md); at m≥22 length 18 is impossible. The common lower witness W='00101110220222202212101', V='01112202222220111' mirrors labels 1 and 2 but not 0, and W can be truncated. These claims are elementary to check given the small table, and are separate from the four-letter calculation.

## Reproduction

Save the [locked support catalogue](https://raw.githubusercontent.com/Destopirow/weak-schur-delayed-fifth/440768cb280cb4aba209155c297cfe7c1e2025b6/parity/delayed-fifth-even/data/groups65.txt) as `groups65.txt` and run `python3 -B verify-mirror65.py` or `node verify-mirror65-independent.js`. Both check the hash before solving. The separate JavaScript implementation derives prohibitions directly from the literal hypergraph, rather than using signed shifts; it matches all 28 node totals. An independent C++ replay also matches them. The support rows were previously regenerated in the [AP60 refinement](../ap60-global-reduction/REFINEMENT1.md).

中文：在 [195] 内，集合 $3[65]\cup(8+3[0,59])$ 恰好需要四种颜色；加上 193 后恰好需要五种。这是对指定子集的强制用色结论，不是 WS(5) 的新数值界。

Keywords: weak Schur hypergraph, induced chromatic obstruction, mirror rigidity, four-colour distance codes, weak five-colouring, 126 vertices, 2824 triples.
