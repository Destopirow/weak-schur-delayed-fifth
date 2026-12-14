# A checked streaming LRAT workflow (only small cases exercised to date)

No new numerical bound is asserted. In particular the running Blaze stream
is not independently archived as LRAT and the earlier single-checker
success criterion is retired. The text RUP produced by the static solver,
if completed, is the input to a separate full verification.

## Trust boundary

The hint generator is untrusted. Its output must pass end-to-end replay:
the same canonical DIMACS, no changes to clauses, one continuous ASCII LRAT
stream, no undocumented hypotheses or fresh variables. Use strict_rup.cc
and the independent CakeML cake_lpr binary from upstream source revision
033aad53d1733bd4b8ca41cf6f1b5fb5d84f8de2. The wrapper strict_cake.sh
requires successful subprocesses AND the exact 's VERIFIED UNSAT' response,
not just an exit code. It feeds Cake via /dev/stdin under Linux.

strict_rup.cc is deliberately a checker only for this sublanguage.
It reads clauses in fixed order; every new ID is consecutive, every
deletion references a live ID, all hint IDs are positive and live.
For each addition, falsify exactly its literals. Scan every indicated
clause. Reject a satisfied or non-unit, non-conflicting hint. A genuine
unit forces its sole unassigned literal. Require a wholly false clause
at the LAST hint, even when the target is empty, and roll back all
assignments before processing the next addition. These are independent
RUP proofs of each clause, by induction. The terminal empty clause is
mandatory, closed by exactly such a conflict without any initial
assumptions. The strict program can forward the accepted lines unchanged
to a second checker; the shell uses pipefail. Do not accept any partial or
benchmark-only result, checker warning, or absence of target evidence.

## Why workers may execute in parallel

Worker j reads the original RUP up to and through its assigned range of B
successive **addition** records, starting at record jB+1. Deletions do not
consume IDs. The prefix is used only to rebuild active clauses and is not
trusted as a proof. The worker emits hints for the next B actual additions,
using global IDs and the original clause ordering. It may close early by
producing a fresh, fully hinted empty clause if root propagation conflicts.
Each nonterminal worker exits with a dedicated batch status; it does not
append an empty clause or claim success.

Prior sections are not re-solved; their live set is simulated using the
same deterministic prefix order. Relevant deletions from that simulation
are emitted at the beginning of the following batch. Unnecessary deletions
may be omitted. A deletion between source additions k and k+1 enters the
batch containing k+1; it can only be emitted at the start of its successor.
Root-satisfied learned clauses still get consecutive IDs and proof hints
from the earliest satisfying root assignment. The speculative ordering
of workers and their internal watch lists do not have to be trusted:
the consumer concatenates in order, accepting no skipped range, and sends
everything to a single checker and then to Cake. A mistaken hint or
out-of-range reference fails that check. The intermediate .zst batch files
are only a bounded spool. The full original DRAT remains on disk.

## Small regressions and deterministic commands

In ws5-study, Python 3.12, g++14.2, gzip and zstd. No third-party Python
module is needed for checking. To locate the independent checker set
CAKE to the official executable path, or use the archived build expected
by src/strict_cake.sh. The older checker used only for ancillary boundary
testing may be located via PINNED_LRAT (default as in src/tandem.sh).
Use assertions in the C++ converter and all Python tests.

    g++ -O3 -std=c++17 -march=native src/strict_rup.cc -o out/strict_rup
    g++ -O3 -std=c++17 -march=native src/wave.cc -o out/wave
    chmod +x src/tandem.sh src/strict_cake.sh
    python -B src/strict_test.py
    python -B src/wave_test.py
    sha256sum -c out/wave.sha256
    export LRAT=src/strict_cake.sh CAKE_HEAP=256 CAKE_STACK=64
    python -B src/wave.py out/streamtest.cnf out/streamtest.proof.gz 2 1700 500
    python -B src/wave.py out/blazetest.cnf out/ap64three-8.rup.gz 2 1181 300

The three integers are simultaneous workers, batch additions, and the
heuristic hot-list refresh interval. 256 MiB Cake heap here is **only
for these small cases**; do not use that setting on Canopy. The synthetic
test enumerates batch sizes 1 through 11 with duplicates among original
clauses, a learned copy of an input clause, duplicate learned clauses,
permuted deletions on and adjacent to cuts, a root-satisfied learned
clause, and exact global empty ID 16; it also checks rejection of the
broken terminal line. strict_test.py uses four positive and nineteen
negative tests. Logs: strict-regress, wave-synthetic2, wave-cake1,
wave-cake-check1, wave-cake2, wave-cake-check2.

The two end-to-end partitioned checks accepted 12,642 additions over
12,435 input clauses (last ID 25,077; 4,359 deletions; 725,507 hints)
and 5,114 additions over 50,639 input clauses (last ID 55,753;
1,824 deletions; 477,223 hints). Each also passed Cake.
The optional cinder timing experiment on only 8,000 late additions is
not a proof, and not a forecast of full-run speed. Use only wave.cc,
not the exploratory code-generation helpers or cinder.cc, to produce
the reproducible parallel hint stream.
