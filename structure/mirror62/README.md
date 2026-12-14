# Verified-in-memory order 62 mirror argument and independent reproduction

Five separately regenerated finite formulas certify the order-62 mirror exclusion. A proof-producing Boolean solver generates a trace; a small verifier checks the trace against the original clauses without calling the solver. The conclusion does not rely on a solver's UNSAT status or on retaining large raw proof files.

**Improvement.** In the notation of [the order-65/66 mirror article](../mirror65/README.md) the result μ₄(m)=59 now holds throughout 62≤m≤66. For the upper bound, truncate to W62 and V60 ([W59/V61](../exact-distance59/README.md) already excludes larger V). For the lower bound use the same public W66 and prefix V59 with no mirrored 0. This result does not require the earlier order 63,64,65 tests, which were separate diagnostics.

A small realization is S = 3[62] ∪ (4+3[0,59]) on [186]. Its induced weak chromatic number is 4, and adding 185 raises it to 5. Indeed v_i=4+3(i−1), w_j=3j: distinct V sums can hit only 185, exactly at i+j=61, and 185+v_i>186. There are 123 sites after insertion, and 930+1770+30=2730 distinct-summand triples. The earlier 195-site ambient realization is superseded.

**Application to the previously listed 125 terminal tests.** At any L≥248 in the d=4, a=4s+2 packet problem with 1≤s≤7, all first 62 multiples of 4 are old. An upper packet has x,y=244−x with opposite odd residues and their signed indices at distance 61. Between them are 60 consecutive old signed V sites; the outer points of the packet are not inside this interval. The high case of the [packet derivation](../ap60-global-reduction/D4-PACKETS.md) forces both central points to have the special colour. Each equal-index-sum mirrored pair of these 60 has physical sum or difference |x−y| (not x+y), which is old because x and y have the same special colour and are distinct odd summands in the corresponding weak triple. It is even, hence distinct from the intervening odd sites. This contradicts the order-62 theorem. Thus upper packets are excluded at L≥248; in particular this removes 3+4+5 upper tests from the previous 125 (s=3,4,5). The 12 counts are the upper packets at starts $a=14,18,22$. Taken alone, this argument leaves 113 terminal tests. [The companion two-wing result](WINGS.md) closes the companion lower-packet exclusions, leaving 104. Neither result changes the numerical WS(5) bounds.

**Inputs and encoding.** Use https://github.com/Destopirow/weak-schur-delayed-fifth/blob/440768cb280cb4aba209155c297cfe7c1e2025b6/out/group62 , 51 groups covering all 47,396,452 normalized W62 words. The five disjoint zero-based half-open slices [0,9),[9,17),[17,24),[24,35),[35,51) cover them. W62 and V60 have exactly one of four colours at every site. W uses first-appearance naming, is weak, and V has all lag constraints. Require at least one missing-colour selector; each excludes its 30 mirror pairs. Require at least one eligible group from the indicated slice, with its supported individual labels. Redundant global exclusions use their union. Number of variables, clauses and SHA-256 in ordinary ASCII DIMACS (p cnf, single spaces, zero and LF) are

    0 501 13517 e5d7025d978b5d3a9e45c01b11b42a7c20da2f562409bf25db27d06023575cf2
    1 500 13093 ad44addfc33572929d19cc0b36ab2f9b1aba73c0ed62452632a48925028ddffd
    2 499 12857 d482fe502ac1854bfb570ece38352fae67b4a769037378f6f54747a3be76c0f7
    3 503 13581 698041d5c8997a1044299f42eb739de4d6f04173917e43beee5b072234219043
    4 508 14822 7c1896a67a021dd5c41732e46893cf66a89597e6908f189e704a8cc4e5c86fc8

Raw proof bytes, checked rule nodes, lemma nodes (every listed lemma here unconditionally derived):
    0    6344735     92686     5950
    1   20460499    287513    17692
    2   17522481    226345    14759
    3   21400297    260946    17368
    4    6917726     89847     5202

**Trust boundary.** Model a clause as a set of signed nonzero literal indices (disjunction). The empty set as a clause means false. A proof represents (H,C), i.e. assumptions H as a conjunction of literals imply the clause C, relative to the regenerated CNF. Only (∅,∅) is accepted. An asserted leaf must be in that CNF. A hypothesis is a singleton implying itself. Rewriting and modus ponens preserve the normalized clause exactly. Unit resolution combines assumptions; every literal dropped from the main clause must have a supplied complementary unit. For the lemma rule, from (H,C) and C⊆Q derive (H minus {−q:q in Q}, Q): were the remaining assumptions true and Q false, all H would be true and C false. Thus even a malicious proof writer cannot supply an invalid rule without detection. Aliases store computed objects only; the final marker is a private sentinel, not a token. No solver status string is used in the checker. Assertions are mandatory. A timeout, a rejected step, an unsupported proof dialect or a missing proof yields no verified result.

**Replay.** Save the [pinned support catalogue](https://raw.githubusercontent.com/Destopirow/weak-schur-delayed-fifth/440768cb280cb4aba209155c297cfe7c1e2025b6/out/group62) as `group62`. Use the system shared library `libz3.so.4` when generating a trace; version 4.13.3.0 produced the reference proofs. On each branch 0 through 4 run `python3 verify-mirror62.py BRANCH`. It asserts the input hash and checks each actual proof to the empty theorem. If a proof has been saved already, `python3 verify-mirror62.py BRANCH --proof FILE` verifies it without opening the solver. Use `--dimacs` to emit just the exact formula for an independently chosen prover. The separate Node program `build-mirror62-cnf.js` reconstructs and checks all five formula hashes in independent code. Neither program uses external services.

中文：把镜像排除规则从 65/66 阶推到 62–66 阶。现在 [186] 内就有指定子集，加入 185 后从恰好四色变为恰好五色。这个结论能排除 12 个先前留下的测试，不是 WS(5) 的新上下界。

Keywords: weak Schur numbers, order-62 distance code, missing mirror colour, certified UNSAT, unit resolution, explicit weak chromatic obstruction, proof replayer.

The ten [portable RUP certificates and their hashes](PROOFS.json) can be checked without Z3 via `python3 -B verify-rup.py mirror all` or `python3 -B verify-rup.py wing all`; see the [two-wing note](WINGS.md). The original SMT-proof replayer remains available for regeneration.
