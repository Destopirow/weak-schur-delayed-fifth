# AP60 refinement 2: 39 candidate lengths and 104 exact tests

Update: [Refinement 3](REFINEMENT3.md) reduces the global disjunction to 81 tests by signed pullbacks; the candidate length list stays the same.

[The order-62 mirror rule](../mirror62/README.md) and [the gap-of-ten two-wing exclusion](../mirror62/WINGS.md) remove all 21 remaining step-four tests at starting positions 14, 18 and 22. This removes the required length range 248–259. The five necessary bands are:

| Candidate lengths | Step |
|---|---:|
| 238–240 | 4 |
| 242–247 | 4 |
| 296–308 | 5 |
| 414–429 | 7 |
| 478 | 8 |

Existence of a weak five-colouring of some length at least 197 with a same-colour 60-term AP is equivalent to positivity of at least one of [the 104 terminal tests](terminal-tests-104.txt) (69 step 4, 14 step 5, 21 step 7; step 8 reduces to step 4 as before). This is an exact finite disjunction, not a decision of that disjunction or an improved numerical WS(5) bound. `python3 -B export-104.py` regenerates and checks the pinned manifest using the original 125-test exporter.
