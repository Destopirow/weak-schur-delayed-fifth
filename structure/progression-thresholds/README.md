# Monochromatic progression thresholds in weak five-colourings

Let $P$N$$ be the longest monochromatic arithmetic progression
possible in a weak five-colouring of the integers from 1 to $N$.
A weak colouring forbids monochromatic $x,y,x+y$ for distinct
positive addends $x,y$.

| Length $N$ | Maximum progression length |
|---|---:|
| 1–194 | $\min(\lfloor N/2\rfloor+1,68)$ |
| 195 | 67 |
| 196 | 65 |
| Every $N\ge197$ that admits a weak five-colouring | at most 64 |

At lengths 194, 195, and 196 the maximizing progression is uniquely
[67,134], [69,135], and [70,134], respectively, with
32,714,496, 7,770,444, and 2,306,640 extremal colour-permutation
orbits. The last row is a statement about every length, not just
a bounded search horizon that might miss later valid colourings.
It does not determine WS(5) or claim that 64 is achieved in
every remaining case.

[Proof and algorithms](paper.md) · [MathML HTML](paper.html) ·
[Earlier certified prefix results](../../README.md).

Run `sha256sum -c SHA256SUMS` and `bash replay.sh` in a
repository checkout with Python 3, Bash, gzip, GNU coreutils,
GCC C++17 and [drat-trim](https://github.com/marijnheule/drat-trim)
(`DRAT_TRIM` may name another executable). The script reconstructs
both CNFs, checks the RUP tapes from a pinned archive, exhausts
all 2,980 single-colour relaxations without a node limit, and
independently counts the 194- and 195-site extremizers. The
referenced companion directories have their own proof replays.

Search terms: weak Schur number WS(5), monochromatic arithmetic
progression, sharp 194 195 196 thresholds, signed distance codes,
orbit census, single-colour hitting cover.
