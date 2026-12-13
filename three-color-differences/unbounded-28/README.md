# At most 28 points under a weak three-colouring of positive differences

**Theorem.** For any finite set (X) of integers, if its distinct positive differences can be split into three weakly sum-free classes, then (|X|le 28). A weakly sum-free class does not contain (a,b,a+b) with (a
e b). There is no diameter bound. Sharpness is not proved, and this does not narrow the ordinary (WS(5)) interval.

- [Research note and proof](paper.md)
- [Exceptional ten-packet case](proof/ENINE.md)
- [Matched packets with one to three doubling chains](proof/PACKET29.md)
- [Matched packets with four or five doubling chains](proof/STARS.md)

## Replay

Run `sha256sum -c SHA256SUMS`, then `bash replay.sh` from this directory. To retain outputs in a particular place, pass an empty scratch directory as the only argument. This needs Python 3, Bash, GNU coreutils and an x86-64 GCC C++17 environment with signed integer overflow checks. It uses no additional Python packages, SAT solvers or network services. Allow about 1 GB of scratch space and approximately an hour of single-core time, depending on the machine. The script prints `ALL_BRANCHES_VERIFIED` only when every branch passes and the listed derived-file hashes match.

Prerequisite results and replays: [ten-packet dichotomy and anchored capacity](../note.tex), [two-dyad restriction and two-ten-packet exclusion](../no-endpoint-exception/README.md), and [enumeration of nine-site packet words](../diameter-643/README.md). The new replay regenerates those raw word catalogues rather than taking them as opaque attachments. It treats the two earlier proved endpoint lemmas as the mathematical inputs.

Search terms: weak Schur numbers; weakly sum-free colouring; positive difference sets; arbitrary diameter; 29-point obstruction; three-colour difference partition; doubling chains; arithmetic-progression witnesses.
