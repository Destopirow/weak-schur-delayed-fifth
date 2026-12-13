# No 30-point integer set admits three weak colours on its positive differences

We prove a bound of **29 points with no diameter restriction**. For an
integer set $X$, colour the distinct positive differences $D(X)$,
not the sites $X$ and not the whole interval up to its diameter.
No colour may contain distinct $a,b,a+b$. The bound is not asserted
sharp and does not by itself improve the bound for WS(5).

- [Paper](paper.md): statement, proof and related literature.
- [Arrangement guide](arrangement.md): detailed exact path search.
- [Verification record](VERIFICATION.md): independently checked counts and hashes.
- [Endpoint no-exception certificate](../no-endpoint-exception/):
  the four ten-groups must all be doubling-paired.
- [Nine-group classification](../diameter-643/) and
  [singleton branch](../unbounded-singleton/): prerequisite certificates.

Run `bash replay.sh` with Bash, Python 3 and GCC or Clang (C++17,
`__int128`). The search uses no SAT solver or network service.
Allow tens of minutes on one core and space for the raw path records.
The replay checks the signed arithmetic, all assertions, the packaged
inputs, branch counts, and both the finite and affine colour tests.
The optional `--independent-pencils` flag uses a separate rational
row reduction and symbolic weak-sum checker for the final affine tests.

| Final search branch | Completed covers | Concrete colour checks |
|---|---:|---:|
| Two ordinary scaled packets | 0 | 0 |
| Two scaled packets, at least one with a free mark | 6 | 0 |
| Translated pure nine vs scaled packet | 559 | 209 |
| Two translated pure nines | 4,211 | 893 |

The last row also generates 3,272,359 formal path records.
The uniform cross-path argument rejects 3,265,920, leaving 6,439
rank-three records. The exact affine replay tests any surviving
exceptional parameters. There are no skipped parameter branches.

Search terms: weak Schur number WS(5), weakly sum-free colouring,
positive difference set, three colours, 29-point upper bound,
30-point obstruction, arithmetic progressions, doubling pairs.
