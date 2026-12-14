# Weak Schur five: the fourth-site gap

- With position 4 omitted, four colours suffice exactly through 107.
- If a colour occurs at position 4 and nowhere else in the first
  104 positions, a five-colouring can reach 111 but not 112.
- At length 208, position 8 cannot be the only even occurrence
  of its colour.

[Proof note](paper.md) · [Searchable HTML](paper.html).
These are specific restrictions, not a new bound for unrestricted WS(5).
A separate search over all possible holes is not part of this result.

Run `bash replay.sh` with Python 3.11+, GNU g++ (C++17),
Bash, gzip, SHA-256 utilities, and
[drat-trim](https://github.com/marijnheule/drat-trim). Set DRAT_TRIM
to the executable path if needed. The script independently
re-enumerates the base and extension counts and verifies all four
included RUP certificates. The enumeration should take a few CPU
minutes or less on contemporary hardware.
