# fixed 53+60 two-wing obstruction, closing the lower packets at L≥248

Five finite CNFs were generated and verified with the same solver-independent sequent checker as the [order-62 mirror result](README.md). The companion proof uses a separate set of proof traces and the same pinned W62 support groups.

**Claim.** W is a weak four-word of length 62. There is no four-letter word on the ordered index set T=[−62,−10] ∪ [1,60] such that V_i=V_j=W_{j−i} is avoided for all i<j in T with j−i≤62. This is 53 sites and 60 sites, with the ten indices −9 through 0 omitted. Neither an arbitrarily placed gap of ten nor arbitrary wing lengths are covered.

**Application.** If a=4s+2, 1≤s≤5 and L≥248, all 62 W-multiples are old. The mirror result eliminates all upper packets, as proved above. For s=1 the successor P=246 is present. If the odd packet is not upper, its odd sites are at most 121 and their largest distinct sum is at most 240. Recolouring P to c cannot make a weak triple: even c sites are 2 mod 4, and no two odd c sites have sum or difference P. This would extend the AP to 61 terms, contradicting [the previously proved exclusion](../ap61-global/AP61.md). Thus only the upper packet is possible, and the order-62 mirror result excludes it. For s=2..5 take the signed odd track X_i=|4i+1| for −M≤i≤M, M=59+s. In any of its three lower packets set j=εi−s+1, choosing ε=1 for all but the third packet at s≥3, where ε=−1. The transformed interval is [−2s−58,60], covering T. In order of increasing s and original lower-packet order, the transformed hole sets are

    s=2   [−2,−1,0],     [−3,−1,0],  [−4,0]
    s=3   [−4,−3,−2,0],  [−5,−2,0],  [−5,−1,0]
    s=4   [−6,−4,−3,0],  [−7,−3,0],  [−7,−2,0]
    s=5   [−8,−5,−4,0],  [−9,−4,0],  [−9,−3,0]

All holes fall in [−9,0], so all of T would be old, against the claim. The argument also works if only a subset of a packet originally had colour c. Thus the d=4 band [242,259] becomes exactly the *necessary* band [242,247]. The five bands are `238..240`, `242..247`, `296..308`, `414..429` and `{478}`; they have 3+6+13+16+1=39 candidate lengths. None is asserted attainable. Among the 125 old tests we remove all 6+7+8=21 with s=3,4,5. The remaining 104 fixed tests have counts 69+14+21. Their simultaneous negative answers are equivalent to the global 60-AP exclusion for all N≥197. This does not imply those answers. The [exact terminal manifest](../ap60-global-reduction/terminal-tests-104.txt) is 85,725 ASCII bytes, SHA-256 01c5ef9ef2e871f8551b2d4c7b1717cc766b053fad22990dcb68662709539568.

**Portable proofs.** All ten mirror and two-wing certificates are archived as ordinary RUP-only DRAT additions, each ending in the empty clause, with SHA-256 in [PROOFS.json](PROOFS.json). From a checkout, with the pinned `group62` file in the current directory, `python3 -B verify-rup.py wing all` verifies the five two-wing traces by pure unit propagation. `python3 -B verify-rup.py mirror all` checks the other five. Neither command opens Z3. 

**Optional regeneration.** Save the same `group62` file as for the [mirror proof](README.md). For each branch 0 through 4 run `python3 -B verify-wings62.py BRANCH`. The options `--proof FILE` and `--dimacs` verify a standalone trace or emit the original DIMACS without calling Z3. Exact input numbers and hashes:

    0 709 24791 3c868e19668a3178eafb2aeb300f0095c4591635538d8b9270a0a6db3c709968
    1 708 24367 dc742f11852fcdfbc7abd8cac36fe38eb6be74bd47e6275cf3e15b9d2ee04c70
    2 707 24131 c2ad9f6cfa4c60224ca6fbfb239fafb54b4e0a4722d3ef3c8c502b5cdfe4ddc1
    3 711 24855 c18955a7297f54a39a14f30aa8291aa5cfcb83855c1053ed1429a8ef463319ef
    4 716 26096 5ef20ed27943472a697519476c059c7078118e85aed08d797c3eb6b19f1d050b

Raw bytes / checked nodes / checked lemmas (all with no remaining hypotheses):

    0    4065293     59105     3644
    1   19839401    264659    16354
    2   30205934    353221    23860
    3   23355649    275121    16556
    4    6784418     87147     4483

The previous 125-terminal reduction is in [Refinement 1](../ap60-global-reduction/REFINEMENT1.md). Regenerate the 104-terminal list with `python3 -B export-104.py` from that proof's directory. Six fields per line are step, start, endpoint length, packet, exceptional even old sites (or `-`), and all old sites; count 69+14+21 by steps 4, 5, 7. The manifest asserts no terminal's satisfiability.

中文：留空中间十格后，两侧分别 53 和 60 格仍不能全用同一套四色。加上镜像排除，AP60 归约从 51 个候选长度、125 个测试收紧为 39 个候选长度、104 个测试。不改变 WS(5) 当前数值区间。

Keywords: weak Schur number, two-wing lag obstruction, AP60, exact proof certificate, 39 candidate lengths, 104 induced terminal tests.
