# A 21-position obstruction to a weak five-colouring of length 208

In any weak Schur five-colouring of the integers 1 through 208,
the following **21 specified positions cannot all have the same colour**:

    6 10 14 18 36 40 41 44 48 53 60 65 69 73 155 156 167 172 183 187 188

More strongly, all five labels must already occur on the 165-site set
W in the [proof](paper.md). Its induced weak-triple hypergraph is
four-colourable, but adding vertex 208 raises the chromatic number to
five. This does not rule out a length-208 colouring in general.

The proof recognises the earlier [closed component](../README.md)
from this single set of 21 positions. An exhaustive four-colour
search on W completes after 656,562,289 nodes in the reference run;
an independently rebuilt executable repeats the same count.
The derived forced-colour implications are independently checked from
explicit triples. The [minimum direct pair covers](independent/)
include all 105 minima among the 42 excluded sites and the unique
minimum among subsets of the chosen 35-site frozen block.

[Proof note](paper.md) · [Searchable HTML](paper.html). Related lower
bound: [Vicenzi et al.](https://arxiv.org/abs/2611.22032) and Fred
Rowley's 207 construction. No numerical change to WS(5).

## Replay

From this directory, run replay.sh via Bash with GNU g++ (C++17),
Python 3.11+ and coreutils. The main replay is solver-free and
takes several CPU minutes. Add the --tables option to also repeat
the cover and projection counts. The independent
minimum-cover instances can be checked with
[drat-trim](https://github.com/marijnheule/drat-trim), for example:

    gzip -dc independent/mincover-42.rup.gz |
      drat-trim independent/mincover-42.cnf -I -w -U

Repeat for mincover-35, covers-complete-35, and covers-complete-42.
The formulas encode the requirement that each site in W have a
complete selected pair, a sequential at-most bound of 20 or 21 on
selected sites, and, for the final coverage check, one blocking clause
per listed minimum cover. Their regeneration is included in
independent/rebuild_min.py, which uses the PySAT cardinality encoder
but no solver.
