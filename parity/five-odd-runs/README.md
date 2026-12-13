# Five runs in the odd subsequence of a weak five-colouring

If the subsequence at odd positions has at most five maximal constant-colour runs, the longest weak five-coloured interval has length **158**. A colour may return after another colour. This is a weaker restriction than [one run per colour](../single-odd-block/README.md), whose maximum is 142.

At 158 there are **four** canonical odd templates, all sharing the same **3,129,006** possible even words. The resulting total is **12,516,024** colour-permutation orbits, or **1,501,922,880** labelled words. There is no claim about a new unrestricted WS(5) bound.

- [Proof and exact enumeration](paper.md)
- [Length-158 witness](witness-158.txt)
- [Replay script](replay.sh)

Verification requires a C++17 compiler, Bash, Python 3, gzip and [drat-trim](https://github.com/marijnheule/drat-trim). Use a checkout of the repository because the independent counter also reads the [previously verified four-colour seed catalogue](../two-odd-colours/README.md). Run:

    sha256sum -c SHA256SUMS
    bash replay.sh

The replay enumerates every viable odd word afresh, checks all covers, verifies two supplied RUP refutations, and independently counts each of the four templates and their shared fibre. No SAT solver is needed.

Search terms: weak Schur partitions, WS(5), odd subsequence, at most five runs, exact length 158, repeated odd colours, Cartesian product of odd and even words.
