# Resumable LRAT production, dependency trimming, strict and Cake checking

This is an optional replacement for the direct Wave pipe. Only the
small regressions have been run. No numerical claim follows.

Wave reading a completed gzip RUP is unchanged (see WAVE.md). Each worker
starts from the initial DIMACS, simulates the prefix from scratch, then
outputs consecutive globally labelled additions for its assigned window.
A worker terminating on a root conflict can emit an *extra* empty clause
after its last ordinary addition, even if that addition exactly completed
a batch. No worker, packer, checksum, or manifest is trusted.

Braid pipes each worker into rethread part, keeping the results as numbered
independent files below an output directory. Every completed file has a
SHA-256 entry written after the file is closed. Rerunning the same build
command checks the original CNF + gzip SHA-256, generator binaries and
parameters, and reuses only completed parts with matching hashes. A
partially written file is not committed. No DRAT generation is restarted.
Only the main ordered window from zero through the first terminating
shard is entered in the manifest. Workers scheduled beyond the end may
have a nonzero status due to the prefix ending at a root conflict;
their output is never used.

CEL1 is an untrusted intermediate for retaining the expensive hints.
Its little-endian header is four ASCII bytes CEL1 then one u32 equal to
the ID immediately before its first addition. Every nonempty block has
three u32 fields: count of additions, uncompressed bytes, compressed
bytes, followed by a Zstd frame of the compressed size. The uncompressed
records store two zero-terminated lists of little-endian u24 integers:
2*abs(literal)+(literal<0), then positive LRAT hint references in order.
Records have consecutive implicit IDs; no deletion is recorded. The
trailer is u32 zero, then a u32 final global ID with bit 31 set if this is
a nonterminal part. IDs above 16,777,215 and variables above 8,388,607
are rejected rather than wrapped. No negative or non-past hint is valid.

For trimming, start with the terminal empty clause, scan the blocks in
reverse and mark exactly the transitive closure of referenced clauses.
For each referenced ID record the latest retained line that uses it.
Renumber retained additions consecutively, without changing any original
DIMACS IDs, and output the retained lines in order with remapped hints.
The RUP-only fragment permits dropping any unused lines. Delaying
deletions cannot invalidate an explicitly checked unit/conflict chain,
since the check concerns only the indicated clauses. Unused initial
clauses get deleted at epoch m, and other clauses can be deleted just after
their last reference (none after the terminal). This yields ONE ordinary
ASCII LRAT file, not separate assumed lemmas. Only accept a successful
end-to-end strict_rup + cake_lpr verification on the **original** CNF.
A programming mistake here cannot substitute for that requirement.

## Commands, new workspace directory for each parameter set

Use the same tools as WAVE.md plus libzstd-dev. No elevated memory/disk
assumptions for the regressions. The 256 MiB setting is for SMALL TESTS ONLY.

    g++ -O3 -std=c++17 src/rethread.cc -lzstd -o out/rethread
    export CAKE_HEAP=256 CAKE_STACK=64
    python -B src/braid_test.py
    python -B src/braid.py build out/streamtest.cnf out/streamtest.proof.gz out/regrA 2 1700 500 6
    python -B src/braid.py check out/streamtest.cnf out/regrA
    python -B src/braid.py build out/blazetest.cnf out/ap64three-8.rup.gz out/regrB 2 1700 500 6
    python -B src/braid.py check out/blazetest.cnf out/regrB

Build parameters: concurrent workers, addition batch, heuristic hot-list
interval and Zstd level. An independent reproducer may simply run the
emit command in place of check, piping its stdout to their own LRAT
checker with pipefail, without invoking Wave or having a RUP trace.
Use one build at a time within each output directory. The default guards
stop scheduling workers below 750 MiB MemAvailable, below 1,536 MiB free
disk, or when accumulated CEL1 files reach 2,200 MiB. They are not a
hard cap for already running workers. The disk MiB thresholds may be
increased/decreased by setting BRAID_MIN_DISK and BRAID_MAX_CEL. A nonzero exit is not a proof.

The tests in logs/braid-regress cover 11 batch sizes, duplicate clauses,
cross-boundary deletions, reordering, truncation, resumption after a
missing commitment, and a malformed final inference on which the packer
succeeds but strict verification fails. Further logs braid-streamtest.ver
and braid-blazetest.ver confirm:

* 8 parts, 882,222 bytes, trimmed 12,642 to 9,123 additions and retained
  532,108 hints; strict and Cake verified.
* 4 parts, 415,675 bytes, trimmed 5,114 to 3,509 additions and retained
  310,549 hints; strict and Cake verified.

No extrapolation of trimming ratio or size is a proven bound. This
approach saves checking and replay costs but does NOT skip generation of
any expensive RUP-to-LRAT worker hints.
