# Nine-site relaxation of the single-block recognizer on [207]

This is a result about **valid full weak five-colourings on [207]**, not arbitrary weak four-colourings of the induced 156-site set. A weak colouring forbids a monochromatic triple x<y, x+y=z.

Use the frozen map of the [single-block recognizer](../single-block/README.md). Write B for its 35 frozen sites of colour 1, D=B∪{2,52,57,171,176,179,180}, and W=[207] minus D. Delete these nine sites from W to obtain X:

    37 76 77 80 151 152 191 192 206

**Theorem.** For any valid weak five-colouring of all of [207], the following are equivalent: X uses at most four labels; at least 34 sites of B share a label; and the colouring is in the specified 207 component up to colour permutation. Consequently any valid weak five-colouring on [208] must use all five labels on X, and no single label can occupy more than 33 sites of B. Neither assertion proves that 208 can or cannot be coloured.

Every site of X completes a weak triple with a pair of B after any one deletion from B, as checked by `check_sets.py`. Thus the 34-site condition implies at most four labels on X. The component has B monochromatic. For the remaining direction, rename a missing colour on X to be the distinguished fifth label; allow it at every other site. Propagate all weak triples on the full 207 sites. The exhaustive search shows that each of the four frozen groups distinct from B is monochromatic, with four different labels. Each group meets X. The established single-block result shows that these four group assignments force the entire frozen map. In that alignment five distinct monochromatic pairs summing to 208 block every label at 208.

## Reproduce the full-word implication

The input includes W∪{208}, four groups, and the nine omissions. The program restricts its domain to [207], then suppresses the distinguished label only on X. It propagates singletons, tries every present ordinary label plus a representative for any symmetric unseen labels and the distinguished label, and terminates a branch when the desired group assignments are forced. No other branch is discarded except for a violated weak triple or empty domain. The replay variant explicitly keeps a valid alternate witness for x/2 in the bit-set propagation, and ran from fresh compilation independently of the original binary.

```sh
python3 -B check_sets.py
g++ -O3 -march=native -std=c++17 -fsanitize=undefined -fno-sanitize-recover=all replay.cc -o replay
./replay 207 11 4200000000 0 <instance.txt
```

The two full checks matched at 3,055,043,111 visited nodes and 28 successful group prunes. Expect `result 0`; `result -1` is a cap and `result 1` a counterexample. Replay used about 41 CPU minutes on the cloud computer. The original `reference.cc` and both observed summaries are included.

## Optional direct pair-cover counts

Exactly 39 of the 595 possible 33-element subsets of B fail to directly cover X. Among subsets of B the minimum size of a pair cover of X is 20, with 21 such subsets; among subsets of D the minimum is 19, attained uniquely. Sharpness concerns only direct pair covers, not all possible triggers. `check_sets.py` checks the exact weak-triple geometry and every listed cover. The `proof/` CNF/RUP pairs establish lower bounds and exhaustiveness. They allow the formally extra difference v−u=u when v=2u in the SAT encoding; this is a relaxation, so UNSAT for the relaxation suffices for every exclusion, while the listed actual witnesses are verified without those differences. The CNFs use sequential counters for a pool of B (35) or D (42). For `all-*` the clauses also block the supplied full list of minimum witnesses. `rebuild_cover_certificates.py` rebuilds these optional CNFs/traces using python-sat from a copy of this directory; the principal theorem uses only the two full enumerations.

This refinement is independent of the lower bound 207 and does not improve the known upper bound 641.
