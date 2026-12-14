# Sharp one-erasure weak Schur distance codes at orders 64–66

This improves the upper argument of the [order-65 result](../ap59-197-201/README.md). It does not rely on unresolved order-63 or order-62 formulas.

**Theorem.** Let W be a weak four-word of length m. Take V on positions [1,L] over the same four labels with at most one blank. Prohibit V_i=V_j=W_{j−i} for occupied i<j with j−i≤m. Distances include the possible blank. The maximum L over all choices is 62 for every 64≤m≤66.

At L≥63 keep [1,63] and the first 64 terms of W. Reflect V if needed to put its possible blank among positions 1,...,32. Normalize the common colour names in order of first occurrence in W. The verified upstream [W64 catalogue](https://github.com/Destopirow/weak-schur-delayed-fifth/blob/440768cb280cb4aba209155c297cfe7c1e2025b6/out/group64) has 11 rows, jointly covering 4,034,838 normalized W64 words. The file has 777 bytes, Git blob 93493572736a33f974b79eb0e18434bbf9e0d38f and SHA-256 62dbb3521885f6875544bd4d1e7576d0eb4ac20ecbf42a34e1b9965ec587c82d. A mask is a union of site labels; only these necessary conditions are used. Split the group indices into zero-based half-open slices [0,2),[2,3),[3,4),[4,11).

Every W or V site has four mutually exclusive label bits; require at least one, except that at V sites 1 through 32 the corresponding deletion bit can satisfy this clause. Require pairwise exclusivity of these deletion bits. Each formula imposes the W weak constraints, first-occurrence naming, the V lag constraints and the mask for its group, or a selector for at least one compatible group for a multi-group slice. The per-site union across that slice gives additional redundant exclusions. A real solution to the combinatorial problem would satisfy one of the four formulas. Each portable proof has passed a solver-independent hinted unit-propagation check, including the final empty addition. The four RUP proofs have respectively 2,314, 8,884, 18,539 and 19,592 additions, 49,329 in total.

For the lower bound use the W66 and single-blank V62 given in the direct checker below. W can be truncated to 64 or 65. This proves the exact joint optimum. It does not assert that any prescribed W or prescribed hole attains it.

**Consequences.** If the first 64 multiples of d in a weak five-word avoid a colour c, every 63 consecutive positions of a signed track |r+dj| with d not dividing 2r must have c at least twice. Indeed the positions are distinct, and the gap h in indices corresponds to a sum or difference dh without a repeated-addend exception. The same holds on a one-sided positive track of any nonzero residue. Thus for m in {64,65,66}, d≥3, 1≤r<d, d not dividing 2r, the induced set d[1,m] union (r+d[0,62]) still needs five colours after deletion of any one site of its second row, whereas replacing 62 by 61 and deleting r+4d permits four. The two-row system is exact for these residues; sums of two second-row sites have neither of their two row residues. Giving all second-row sites a new colour proves the five-colour upper bound.

Also consider the word [1,N] with at most one deletion, permitted only strictly after 2a, and the intact block [a,2a] monochromatic in five colours. For a=65,66,67 the exact maximum is 2a+62 (192,194,196). Differences exclude the block colour on [1,a−1], and distinct sums exclude it on every occupied site from 2a+1 through 2a+63 when that endpoint is present. This gives the forbidden one-deletion code at the next length. Conversely insert a+1 copies of a fifth colour between the prefix W of length a−1 and V. No low sum reaches V and no two members of V sum inside the word. The script also verifies all triples directly; the sole omitted sites are 135,137,139, respectively. This does not change any bound on the unrestricted full-word problem.


Run `node verify-erasure64.js` to rebuild the four CNFs and check every RUP addition without a SAT solver. Run `python3 witnesses-and-formulas.py` for the sharp witness and the punctured diagonal examples. The pinned catalogue, compressed traces and SHA-256 manifest are included next to this note.

**中文摘要：**允许删除一格时，64、65、66 阶弱四色差距码的最大跨度均恰为 62。此结果给出三个删位对角段的精确最大长度，不改变一般五色弱 Schur 数的上下界。

Keywords: weak Schur number, one arbitrary erasure, 64 lags, robust distance codes, exact span 62, punctured monochromatic block, portable RUP.
