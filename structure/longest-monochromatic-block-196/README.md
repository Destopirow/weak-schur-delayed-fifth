# The longest monochromatic interval in a weak five-colouring of [1,196]

The maximum length of a monochromatic arithmetic progression in a weak five-colouring of [1,196] is **65**, attained only at [70,134]. In every weak five-colouring of [1, N] for 197 ≤ N ≤ 258, there is **no 65-term monochromatic progression**, including for N = 208.

The maximum length of a same-colour **interval of consecutive
integers** in a weak five-colouring of [1,196] is exactly **65**.
It occurs only at **[70,134]**. There are **2,306,640** such colourings
up to label permutation, and the colour of the interval has
exactly the full class [67,68] ∪ [70,134] ∪ {136}.

These shape restrictions are unconditional for the stated lengths,
not an upper bound on WS(5). They concern arithmetic progressions
of actual integers, not runs in the odd subsequence.

[Paper](paper.md) · [HTML with MathML](paper.html) ·
[Complete classification at length 196 with a delayed fifth colour](../../reconfiguration/closed-196-prefix/README.md).

With Bash, Python 3, GCC C++17, gzip, GNU coreutils and
[drat-trim](https://github.com/marijnheule/drat-trim), run
`bash replay.sh`. Set `DRAT_TRIM` if the checker is not on your
path. The script replays the linked 196 result by default and
independently generates the 63- and 64-prefix catalogues, the two
additional CNFs, checks the RUP proofs from the pinned archive, and verifies the sharp 64-prefix distance-code bound and the supplementary 63-prefix exclusion.

Search terms: WS(5), weak Schur number, monochromatic interval,
maximal consecutive block length 65, exact count at 196.
