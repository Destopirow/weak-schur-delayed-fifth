# Delaying the fifth colour on the even subsequence of a weak Schur partition

If the first **65** even sites (2 through 130) use at most four colours, the exact maximum length of a weak five-colour partition is **190**. The maximum stays **190** when the condition is imposed on the first 66 even sites (2 through 132). The fifth colour can appear on odd sites anywhere, and later even positions are unrestricted except by weak sum-freeness. This is an exact result for a restricted family, not an improvement to the unrestricted $WS(5)$ bound.

- [Proof and computational reduction](paper.md)
- [Length-190 witness](witness-190.txt)
- [Reproducible formulas and exhaustive enumeration](replay.sh)

The verification uses a C++17 compiler, Python 3, Bash, gzip and [drat-trim](https://github.com/marijnheule/drat-trim). The four-colour 66-prefix catalogue is in the [sibling proof](../two-odd-colours/README.md); use a repository checkout. Run the following. The [pinned public archive](https://github.com/Destopirow/weak-schur-delayed-fifth/tree/3076d427ae570cead21711c5d542dd4cdd59c743) downloads without an account and its checksums are verified locally.

    sha256sum -c SHA256SUMS
    bash download-proofs.sh
    bash replay.sh

Set `DRAT_TRIM` if the verifier binary is not on your path. The script regenerates the entire catalogue projection at 65, confirms every intermediate mask, then verifies all eight proofs. Allow several minutes.

Keywords: weak Schur number WS(5); first 65 even positions; first 66 even positions; four-colour prefix; fifth colour delayed on the evens; exact maximum 190; obstruction at length 191.
