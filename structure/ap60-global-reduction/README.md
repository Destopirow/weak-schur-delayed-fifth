# Global AP60 reduction for weak five-colourings

At word length **at least 197**, 60 monochromatic terms in arithmetic progression can occur only in these **necessary** bands. No listed length is claimed attainable.

| Candidate word lengths | Necessary step |
|---|---:|
| 238–240 | 4 |
| 242–259 | 4 |
| 296–308 | 5 |
| 414–429 | 7 |
| 478 | 8 |

There are **51 candidate lengths** after the [first refinement](REFINEMENT1.md) (the base reduction gave 59). Existence of any such progression anywhere in this range is equivalent to at least one of **125 explicit induced four-colouring tests** being positive. Each test is at the progression's minimum tested length; the disjunction is not a classification of attainment at each individual length. The reduction does not resolve those terminals or change **207 ≤ WS(5) ≤ 641**.

[Global proof](GLOBAL.md) · [105 exact step-four packets](D4-PACKETS.md) · [Middle step-four starts](D4-LARGE.md)

## Reproduce

- `python3 -B audit105.py` independently reconstructs the 105 step-four packets and checks the seven bare DIMACS hashes.
- Save the [locked 66-site four-word catalogue](https://raw.githubusercontent.com/Destopirow/weak-schur-delayed-fifth/440768cb280cb4aba209155c297cfe7c1e2025b6/parity/two-odd-colours/even-66-catalogue.txt.gz) as `even-66-catalogue.txt.gz` in the working directory. `python3 -B verify_global.py` verifies its SHA-256, then checks step three, the candidate seed lists, and the upper boundary tests.
- The [first refinement](REFINEMENT1.md) replays 259 induced exclusions at length 260 and two step-five exclusions.
- `python3 -B export_tests.py > terminal-tests.json` exports the exact vertex sets without a solver. A hyperedge is a literal triple `x < y, x+y` whose three vertices are retained. The JSON also gives the fifth colour for reconstructing a full witness.

A second implementation using literal triples independently reproduced the short exclusions. Neither reproduction asserts a terminal solution. 中文：51 个长度是**尚不能排除**的候选；125 个四染色测试与全域存在性等价，仍未判定，不改变 WS(5) 的数值界。

Keywords: weak Schur numbers, WS(5), AP60, arithmetic progression, exact reduction, induced hypergraph, computational certificates.
