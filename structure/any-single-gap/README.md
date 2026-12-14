# One puncture in a four-colour weak Schur interval

**The largest length admitting a weak four-colouring after one site
is removed is 107.** At length 101 the removed site can only be
1 or 4. At every length from 102 through 107 it can only be 4.

Two consequences for weak five-colourings:

- If the full length is at least 112, each colour appears at least
  twice among the first 104 sites.
- If the full length is at least 208, each colour also appears at
  least twice among the even positions 2, 4, …, 208.

In particular, a length-208 colouring with a colour occurring only
twice would have to use one of [these 527 pairs](reference/candidate-pairs.tsv)
for those two positions. This is a necessary list, not an
assertion of existence or an exclusion of every pair.

[Proof note](paper.md) · [Searchable HTML](paper.html) ·
[Fixed-hole lifts](../fourth-site-gap/README.md).

## Replay

Run replay.sh via Bash, with GNU g++ (C++17), Python 3 and
SHA-256 utilities. The unsplit reference enumeration takes
about 20 CPU minutes on the reference cloud machine.
The replay leaves assertions enabled and checks exact counts
and witness lists. A timeout, cap, or interrupted run is not
an exclusion. This is not a new numerical bound for unrestricted WS(5).

The independently rebuilt run matched all listed counts and witnesses at
39,606,492,758 visits; see [its log](reference/independent-census.log).
