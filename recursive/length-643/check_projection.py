"""Confirm a deletion-free RUP stream is the ordered addition projection
of an independently verified LRAT proof with no RAT hints."""
import gzip
import sys

raw_lrat, core_gz = sys.argv[1:]
open_lrat = gzip.open if raw_lrat.endswith(".gz") else open
with open_lrat(raw_lrat, "rb") as lrat, gzip.open(core_gz, "rb") as core:
    added = deleted = 0
    for row in lrat:
        ident, rest = row.strip().split(maxsplit=1)
        assert ident.isdigit()
        if rest.startswith(b"d "):
            deleted += 1
            continue
        if rest.startswith(b"0 "):
            clause, hints = b"", rest[2:]
        else:
            clause, sep, hints = rest.partition(b" 0 ")
            assert sep
        assert hints.endswith(b" 0") and b"-" not in hints
        recip = core.readline().split()
        assert recip and recip[-1] == b"0"
        assert sorted(recip[:-1]) == sorted(clause.split())
        added += 1
    assert not core.read(1)
    assert not clause
    print(f"{added} additions identical, including the empty clause; "
          f"{deleted} deletion commands omitted; no RAT hints")
