# The five-colour weak Schur number is at most 642

**207 ≤ WS(5) ≤ 642.** Every weak Schur colouring of the first 643 integers into five colours is ruled out; the exact value remains open. The certificate makes no assumption about a 207-colouring, delay of the fifth colour, periodicity, or any prescribed colour class.

[Research preprint (PDF)](note.pdf) · [LaTeX](note.tex) · [Verification record](verification.txt) · [Pinned certificate parts](https://github.com/Destopirow/weak-schur-delayed-fifth/tree/ed2ce2fffb9c77e6d63d63e6380cee8a761deed8/parts)

## Replay

From this directory, use Python 3, gzip, SHA-256 utilities, and [drat-trim at revision 2e3b2dc](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985).

    mkdir -p proof-download
    curl -fsSL https://codeload.github.com/Destopirow/weak-schur-delayed-fifth/tar.gz/ed2ce2fffb9c77e6d63d63e6380cee8a761deed8 | tar -xz --strip-components=1 -C proof-download
    bash replay.sh proof-download/parts

The script checks all file digests, independently enumerates 190,635 arithmetic event tests, reconstructs the 268,762-variable, 919,014-clause formula, and replays a reverse-unit-propagation-only proof. Proof checking can take hours; a solver's UNSAT response alone is not evidence. The downloaded 35,928,596-byte compressed certificate contains the exact ordered projection of 881,666 additions from the independently checked LRAT proof, through the empty clause. Keeping clauses in place of deletion commands cannot invalidate a RUP inference. The full reference run was confirmed by both the RUP/DRAT and LRAT verifiers.

For context, the preceding [recursive certificate](../) excludes length 644. The lower construction of 207 is described by [Vicenzi et al.](https://arxiv.org/abs/2611.22032), who credit the prior construction from Fred Rowley. The new certificate changes the upper bound, not the lower bound.

中文：用两种程序核对长度 643 的五色弱 Schur 染色无解证书。上界降到 642；精确值未定。
