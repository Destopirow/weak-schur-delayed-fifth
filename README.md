# RUP certificate excluding length 643

These are ordered parts of the gzip-compressed deletion-free RUP
certificate excluding a five-colour weak Schur colouring of [1,643].
The certified upper bound is WS(5) ≤ 642. The exact value is not known.

Run `sha256sum -c SHA256SUMS-PARTS` inside `parts/` and concatenate
`parts/part-*` in lexical order. The combined SHA-256 is
`88683bfafbc4423c9c7da5c4e871a6eb09c5fd3ca69919b67ec8f3b8ae82a2fb`.
The input CNF SHA-256 is
`34aa763ffa2ec772d412edd563817a1cd686955e0df8d238d7e2397f0e735525`.

The mathematical preprint, formula emitter and verification command are
in [recursive/length-643](https://github.com/Destopirow/weak-schur-delayed-fifth/tree/main/recursive/length-643)
on the main branch. The deletion-free stream is the ordered addition
projection of an independently checked, zero-RAT LRAT proof. Retaining
clauses cannot invalidate a reverse unit propagation step.
