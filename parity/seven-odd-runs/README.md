# Exact threshold for at most seven runs in the odd subsequence

A weak five-colouring has **at most 170 sites** if its odd subsequence
has at most seven maximal constant-colour runs. At 170 there are four
odd templates and **26,589,898** extremal colour-permutation orbits
(**3,190,787,760** labelled colourings).

This extends the [one-through-six-run thresholds](../odd-run-budgets/README.md).
It implies that a length-208 candidate, or indeed any valid word of
length at least 171, has at least eight odd runs. It does not decide
whether a length-208 colouring exists or improve the unrestricted upper bound.

- [Paper and proof](paper.md) · [HTML with MathML](paper.html)
- [One directly checkable 170-site witness and three other extremizers](proof/blocks170.good)
  (each row is forbidden-palette mask, even half-word, odd half-word).
- [Computed formulas' checksums](FORMULAS-SHA256SUMS), verified by the replay.

In a repository checkout, run `sha256sum -c SHA256SUMS` and
`bash replay.sh` with Bash, Python 3, GCC C++17, gzip, GNU coreutils,
and [drat-trim](https://github.com/marijnheule/drat-trim) (`DRAT_TRIM`
may specify the executable). The replay verifies the prerequisite
odd-run results, regenerates the entire candidate projection, checks
both RUP refutations, and independently recounts all even fillings.
Allow several minutes on one core; the uncompressed tapes are streamed.

Search terms: weak Schur number WS(5), parity projection, odd
subsequence runs, seven odd blocks, exact 170 threshold, extremal census.
