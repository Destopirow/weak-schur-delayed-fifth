# A sharp one-erasure distance code and 59-term progressions at N=197,...,201

This note extends the [202–231 classification](../ap59-202-231/README.md) to lengths 197–201 using a separately verified one-erasure distance-code bound. The 202–231 proof does not use the erasure theorem. Neither result changes the unrestricted WS(5) bounds.

## Exact one-erasure threshold

Let W be a weak four-word on [m]. Let V be a word over the same four symbols with positions in [L], except that at most one position is left blank. Require no equality V_i=V_j=W_{j−i} for occupied i<j and j−i≤m. The index gap includes the blank, not a compressed distance. For each of m=65,66 the maximum possible span L is **62**. This is an optimal joint choice of W, the hole and V; it is not a claim that every W attains the value, or that every hole position does so.

For the upper bound, if L≥63 restrict to the first 63 positions and keep only the first 65 symbols of W. Reflect V if necessary so a possible blank is at an index ≤32. Use first-appearance normalization of W, acting on V by the same permutation. Use the upstream W65 cover (seven first-16 groups from the verified order-65 catalogue, total 574,939 normalized words, SHA-256 aa6ea04ff4fe861f6d6622416d881bd647002b61d5556c7321448b7a683c5434). A position mask gives the union of allowed letters; retaining only this union loses no actual W. This is a verified upstream input, not a new enumeration here. One can regenerate this exact table with the repository's structure/ap61-global/catalog.cc at parameters 65 16.

The three formulas use respectively zero-based groups {0}, {1}, {2,3,4,5,6}. The W and V sites get four bits each. Require at most one everywhere; require at least one except for the 32 potential blank sites, where a single auxiliary bit can satisfy the clause in place of the four symbol bits. The auxiliary bits are pairwise exclusive. Thus at most one site can lack a symbol. Require all weak triples on W and every lag constraint on V. A multi-group branch also has selectors, requiring one selected group and its masks. Consequently every genuine assignment must satisfy one formula. The three portable deletion-free RUP traces have 6,585, 10,181 and 4,173 additions including their final empty clauses. Each has passed local clause-by-clause unit-propagation checking against the formula below, independently of the solver's verdict.

A sharp witness has W of length 66 and V of length 62 with only position 5 blank; the script checks every constraint directly. Truncating W gives the same lower bound for 65.

### Consequences not requiring any new search

* In a weak five-word, suppose the first 65 multiples of d lack a label c. Whenever d does not divide 2r, every signed track |r+dj| of 63 consecutive indices in range must contain c at least twice. Distinct absolute values cannot collide, and at index gap h the corresponding sum or difference is dh; nonzero residues prevent repeated addends in the difference case. The same conclusion holds along a one-sided positive track of nonzero residue even when d divides 2r. A 63-term old window with one arbitrary c is now also impossible.
* For d≥3, 1≤r<d and d not dividing 2r, the set d[1,m] union (r+d[0,62]) has weak chromatic number five even after deleting any one site from the second row (m=65 or 66). In these two rows the only weak triples are W triples and the lag triples: the sum of two second-row points is in neither residue 0 nor r. Five labels suffice by assigning the second row a new symbol. For the row r+d[0,61], deleting r+4d permits four labels, by the witness.
* In [1,N] with at most one site deleted **strictly after 2a**, require the full block [a,2a] to be monochromatic in a weak five-colouring. For a=66 and 67 the exact maximum N is 2a+62, i.e. 194 and 196. The first a−1 points must lack the block colour by differences, and through 2a+63 all occupied tail points must lack it by distinct sums from the block. This gives the forbidden two rows at the next length. Conversely concatenate W truncated to a−1, a+1 copies of a new label and the displayed V, deleting site 2a+5. Low-low sums cannot reach the tail and tail-tail sums exceed the length. The script additionally checks both full punctured words directly. This is a one-site erasure variant, not a new full-word lower bound.

### Replay data

Run `node verify-erasure.js` for a solver-free, literal RUP replay. The verifier reconstructs all three DIMACS formulas and checks the compressed and uncompressed proof hashes before verifying every addition. The `groups65.txt` support masks are pinned to the [published complete grouped catalogue](https://github.com/Destopirow/weak-schur-delayed-fifth/blob/440768cb280cb4aba209155c297cfe7c1e2025b6/parity/delayed-fifth-even/data/groups65.txt). `python3 witnesses-and-formulas.py` directly verifies the W/V sharp witness, both punctured weak words, and all DIMACS hashes.

## Completing the low-length 59-AP classification

Fix 197≤N≤201 and let A=a+d[0,58] have colour c in a full weak five-word. Use the already verified inputs to the 202–231 classification, together with the preceding one-erasure threshold only where indicated. The tests still preserve existence at the given N, and still do not assert the outcome of any old four-colour test.

**Step 3.** As before d≥4 cannot fit and a multiple start for step 3 is impossible by the first-pair sum. Thus a≤27 with a not divisible by 3. The first 58 multiples are old by differences. For a≤5 the first 61 distinct-pair sums of A give an impossible old track by W58/V61. For a≥6 any c multiple q=3k with 59≤k≤65 would give the 59 old points |a+3j−q|, j=0,...,58, extended backwards by q−a+3, q−a+6. Both are in range because a≥6, and old by sums since q≥3a, exactly as in the adjacent length range. Thus all the first 65 multiples are old.

Write k=3−(a mod 3). Consider the 64 sites k+3j for j=2,...,65, all between 7 and 197. Any c site x there is ≤2a, since all later sites of this residue are sums of distinct members of A. If x<a/2, A−x is an old 59-track: 2x<a excludes the possibility that the resulting difference equals the smaller addend x, and a positive subtraction cannot equal the larger site. The next two sites a+177−x,a+180−x are in range since x≥7 and N≥a+174, and old by distinct sums since their residue is 2a and their values are greater than 2a. This contradicts W58/V61. Thus x≥a/2. Two distinct such c sites would sum into A since their sum is congruent to a and lies in [a,4a] with 4a≤a+174. This leaves an old row of span 64 with at most one erased site against the old W65, contradicting the one-erasure theorem. No step 3 remains.

**Step 2.** Keep the odd indexing from the 202–231 note. The all-even case remains impossible. For odd first index s≤29 the first 67 even indices are already old by sums and differences. If the first c has odd index r<s, the same joining argument as for 202–231 leaves at most two holes at indices ≥60 in the first 73 even indices, excluded by Late73. Hence s=r=30 or 31. For s=30 the only possible even c is 118 (index 59), and WS(4)=66 requires it. No later odd c of index t≥89 is possible, since t≤101 and t−[30,88] contains 59. This gives precisely A=59+2[0,58] with extra 118. For s=31 the only possible even c sites are 118,120,122. At least one of 118 and 120 must be c. Otherwise adding 179 to c is legal: a conflict at this odd site must involve an even c. As a sum, 179 can only be 122+57, with 57 old. As an addend with another odd site, its sum is larger than the only possible even c site 122; as an addend with 122, the sum is out of range. This would give 60 consecutive odd c, impossible. Index 90 is already excluded by the 60-AP theorem, and t≥91 again contradicts a c at even index 59 or 60. Thus the earlier saturation by all of 118,120,122 is valid. This argument does not apply PUNCTURE at 101 even indices when fewer than 101 are present.

**Step 1.** Use the 202–231 proof with the same bounds except that in the late case a+x>N−60 the lower bound on a+58−x is now N−1−2x≥72, still enough for Late69. In the final y case discard y+125 if greater than N (only y=73,N=197). The old [y+1,y+60] still forces y+61 in range, and A+62 covers the in-range sites from a+62 onwards even when there are none. The E(65), M(62), PUNCTURE at 101 on the original interval and all early length-60 exclusions still apply. The row with low extras {59,a−60} still requires a≤130 or a even. No claim about a one-hole four-word on [100] was needed.

Thus for 197≤N≤201, use the same step 1 list with that truncation, and use the two step 2 rows just described. These calculations list all 351 maximal candidate cells over the five distinct lengths, with no four-colour solving of their complements. Every row's c set is weak and inclusion-maximal; recolouring to an allowed superset and conversely filling that superset c justify the exact disjunction as in the larger range. In particular, for **every** 197≤N≤231, any monochromatic 59-term AP can only have step 1 or 2, and its colour is absent from the first 57 sites.

Run `python3 verify-low.py` to enumerate and verify all 351 templates with per-length hashes. None of the residual four-colour tests is decided by this classification.

```text
197 69 47808 5e9e939023aa1eb0f55b0ea96e2a986d5bc1f74ca038a7b199739f41c459d1ed
198 70 48785 eaf3a1ea4203046d9457767434e9682b59559b4f04caaef635d3688b111a19b9
199 70 49069 938a4591fcd318d55f758214d96d567adf3733ee1fef52974589f79eeef12890
200 71 50058 94fad00182d05303b422d6e1afc62bfc1f4d6093a6f0a2afaf7cf5c3945f857b
201 71 50346 e62eb2cdcf9515e3f7ece3e9742a6e29e6941ac76eb670e4e9e770859aba7a4d
```

**中文摘要：**允许删掉任意一个位置，65 或 66 阶弱四色差距码的最大跨度都是 62；三个无需 SAT 求解器的 RUP 证书给出上界。这把 59 项同色等差数列的结构分类补到 197–201，未改变 WS(5) 的上下界。

The same exact one-erasure span is now [proved at order 64 as well](../one-erasure64/README.md); the smaller order-65 certificates above still suffice for the AP59 extension.
