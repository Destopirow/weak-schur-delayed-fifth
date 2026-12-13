# Exact thresholds for one through six odd runs

In a weak five-coloured interval, a run means a maximal constant-colour block of the **odd subsequence**. The same colour can return in multiple runs. The exact longest length under each run budget is:

| At most this many odd runs | Maximum length | Extremal orbits up to colour permutation |
|---:|---:|---:|
| 1 | 133 | 29,931 |
| 2 | 133 | 1,735,998 |
| 3 | 134 | 59,862 |
| 4 | 152 | 311,946 |
| 5 | 158 | 12,516,024 |
| 6 | 164 | 58,318,588 |

At 164 there are six canonical odd templates. [The proof note](paper.md) gives the templates, the size of each compatible even family, and the size of their union and intersection. This extends the earlier [five-run theorem](../five-odd-runs/README.md), whose proof bundle is retained. No unrestricted WS(5) upper bound is claimed.

Use a repository checkout to retain the sibling four-colour prefix catalogue and five-run RUP proofs. Run `sha256sum -c SHA256SUMS` and `bash replay.sh` with GCC C++17, Python 3, gzip, GNU coreutils and [drat-trim](https://github.com/marijnheule/drat-trim). Set `DRAT_TRIM` to the verifier path if needed. The script reruns the prerequisite selector proof, independently generates all odd candidates, checks masks and RUP refutations, and recomputes all counts. Allow several minutes on one core.

Search terms: WS(5), weak Schur partitions, odd subsequence, bounded runs, six odd runs, exact 164 threshold, extremal orbit classification.
