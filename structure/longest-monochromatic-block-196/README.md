# The longest monochromatic interval in a weak five-colouring of [1,196]

The maximum length of a monochromatic arithmetic progression in a weak five-colouring of [1,196] is **65**.

The maximum length of a same-colour **interval of consecutive
integers** in a weak five-colouring of [1,196] is exactly **65**.
It occurs only at **[70,134]**. There are **2,306,640** such colourings
up to label permutation, and the colour of the interval has
exactly the full class [67,68] ∪ [70,134] ∪ {136}.

Only the unit-step extremizers have been classified here. This is an unconditional statement about the permitted shape of
a *length-196* weak five-colouring. It is not an unrestricted upper
bound on WS(5). It is also about the actual integers, not runs in
the odd subsequence.

[Paper](paper.md) · [HTML with MathML](paper.html) ·
[Complete classification at length 196 with a delayed fifth colour](../../reconfiguration/closed-196-prefix/README.md).

With Bash, Python 3, GCC C++17, gzip, GNU coreutils and
[drat-trim](https://github.com/marijnheule/drat-trim), run
`bash replay.sh`. Set `DRAT_TRIM` if the checker is not on your
path. The script replays the linked 196 result by default and
independently generates the 63- and 64-prefix catalogues, the two
additional CNFs, and checks the RUP proofs from the pinned archive.

Search terms: WS(5), weak Schur number, monochromatic interval,
maximal consecutive block length 65, exact count at 196.
