# A repair limit for a deleted colour and one missing site

Start with a valid five-colouring of [1,N], N≥104. In its first
104 sites, erase one chosen colour and remove one chosen site.
Try to fill all other sites with the four remaining colours so
the result is a weak colouring. Count the number of changes at
originally unerased, nonremoved sites.

If zero such changes are allowed, the exact maximum full length
is **119**. If one is allowed, it is **127**. In particular, at
length 208 any such attempted repair requires at least two
changes of the other colours. This is independent of the number
of times the erased colour occurs.

[Proof](paper.md) · [Searchable HTML](paper.html) ·
[One-hole census](../any-single-gap/README.md). These are restricted
maxima and do not improve 207 ≤ WS(5) ≤ 641.

From this directory, run replay.sh via Bash with Python 3.11+,
python-sat 1.9.dev27, gzip, SHA-256 tools and drat-trim. PySAT is
used only to generate sequential counter clauses, not to solve
any formula during replay. Set DRAT_TRIM to the verifier
executable if it is not in PATH.
