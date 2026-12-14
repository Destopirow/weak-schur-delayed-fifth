# Tightening the global AP60 reduction to 51 lengths and 125 tests

In the [base reduction](GLOBAL.md), replace the candidate band `242..267`
by `242..259`; the other bands are unchanged. There are now 51 candidate
lengths. On the terminal list, remove all 19 step-four tests at starts
26 and 30, and both step-five tests at start 12. This leaves exactly
125 tests (90 at step four, 14 at step five, 21 at step seven).
The statement is still a disjunction over all lengths; attainment at an
individual length is not asserted. This refinement does not determine WS(5).

**Step 5 at a = 12.** In both of its maximal packets, all first 61 multiples of 5 are old. On |5j+1|, −61 ≤ j ≤ 61, all sites fit within 307. Their holes (i.e. sites of colour c) are exactly the signed indices (−1,2) for X={2,3,4,11} and (−1,1) for X={3,4,6}. Reverse the first track. Then the two pairs (−2,1), (−1,1) are both in the public [`four` projection](../ap61-global/AP61.md) with t=1: x,y are (7,5) and (3,5), with doubles in 6+4[0,60] and difference 2. Both packets fail. This removes two terminals without changing the upper length 308 of the step-5 band.

**Step 4, a=4s+2, 1 ≤ s ≤ 7, L ≥ 260.** Invoke the packet proof and extension consequences in the [step-four packet derivation](D4-PACKETS.md) at the full length L. All 65 sites 4,8,...,260 are old. All odd c sites within 260 lie in a packet q for this s. If s≤4 then P=4s+242≤260 and the packet must be upper. Otherwise any packet is retained. In the explicit list, upper means max(q)≥123. Therefore only 37 possible q occur. Use the seven old-letter support masks from the already verified W65 catalogue [groups65.txt](https://github.com/Destopirow/weak-schur-delayed-fifth/blob/440768cb280cb4aba209155c297cfe7c1e2025b6/parity/delayed-fifth-even/data/groups65.txt). At each q and each mask, test only the induced complement on old multiples of 4 and odd sites through 260 except q. Ignore all 2 mod 4 constraints. With packets from the packet derivation and the same induced solver as the step-three tests, the complete check uses 259 induced instances, 1,136,912 search visits, maximum 19,102. All results False, no UNKNOWN. Cases s=6,7 have N0≥260 and thus disappear entirely.

## Reproduction

Run `python3 -B verify_refinement1.py` in a directory containing the [locked
65-site support catalogue](https://raw.githubusercontent.com/Destopirow/weak-schur-delayed-fifth/440768cb280cb4aba209155c297cfe7c1e2025b6/parity/delayed-fifth-even/data/groups65.txt)
saved to `groups65.txt`. The solver raises an assertion when any instance
is feasible or hits its safety cap; no capped run is used as an exclusion.
The result is 259 completed UNSAT instances, with 1,136,912 recursive visits,
maximum 19,102. A separate literal-hyperedge implementation produced the
same totals. The seven support rows were also independently regenerated
by exact enumeration of all 574,939 canonical four-colourings of [65].
The [original catalogue replay](../../parity/delayed-fifth-even/README.md)
also regenerates the support rows.

Run `python3 -B export_tests.py` for the 125 terminal instances (use
`--baseline` for the 146 in the base proof). The output is solver-independent.
