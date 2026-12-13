# One contiguous odd block per colour in weak Schur partitions

Suppose every colour appears either nowhere or in a single contiguous block of the **odd subsequence** of a weak Schur colouring. The exact maximum length is **19** for three colours, **50** for four and **142** for five. There are exactly **1,706,784** five-colour extremizers up to relabeling, and **204,814,080** labelled words. The property concerns each colour separately, not a cap on the total number of runs. The even subsequence is unrestricted except for weak sum-freeness.

[Paper: proof and extremal classification](paper.md) · [Length-142 example](witness-142.txt).

The proof combines an elementary early/late reduction with short independently checked RUP certificates. From a GitHub checkout run `sha256sum -c SHA256SUMS` and `bash replay.sh` using Python 3, gzip and [drat-trim](https://github.com/marijnheule/drat-trim). If needed, set `DRAT_TRIM` to the verifier executable. The count uses the complete normalized four-colour prefix catalogue from the [earlier verification package](../two-odd-colours/README.md).

Search terms: weak Schur numbers WS(5); one contiguous odd block; odd-indexed subsequence; five colours; sharp 142 threshold; exact extremizer count.
