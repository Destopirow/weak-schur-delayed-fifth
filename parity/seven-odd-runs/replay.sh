#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${DRAT_TRIM:=drat-trim}"
export DRAT_TRIM
here=$PWD
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
bash ../odd-run-budgets/replay.sh
g++ -O3 -std=c++17 -ftrapv run-generator.cc -o "$tmp/run-generator"
g++ -O3 -std=c++17 -ftrapv count.cc -o "$tmp/count"
for n in 170 171; do
    "$tmp/run-generator" "$n" 7 2500000 ../five-odd-runs/proof/blocks159.cores ../odd-run-budgets/proof/blocks165.cores ../odd-run-budgets/proof/blocks153.cores >"$tmp/runlist.$n"
    python3 -B -c 'import sys
for row in map(str.split,sys.stdin):
    assert row[0]=="7" and len(row)==9
    print("".join(c*int(m) for c,m in [x.split(":") for x in row[1:-1]]),row[-1])' <"$tmp/runlist.$n" >"$tmp/candidates.$n"
    python3 -B check_coverage.py "$n" "proof/blocks$n.cores" "proof/blocks$n.good" "$tmp/candidates.$n" "$tmp/blocks$n.cnf"
    LC_ALL=C cat "proof/tape/$n"/part-* >"$tmp/blocks$n.rup.gz"
    (cd "$tmp";grep "blocks$n.rup.gz" "$here/proof/CONCAT-SHA256SUMS" |sha256sum -c)
    gzip -dc "$tmp/blocks$n.rup.gz" | "$DRAT_TRIM" "$tmp/blocks$n.cnf" -I -w -U >"$tmp/blocks$n.log"
    tr -d '\r' <"$tmp/blocks$n.log"|grep '^s VERIFIED'
done
(cd "$tmp";sha256sum -c "$here/FORMULAS-SHA256SUMS")
gzip -dc ../two-odd-colours/even-66-catalogue.txt.gz >"$tmp/seeds"
"$tmp/count" "$tmp/seeds"
echo SEVEN_ODD_RUNS_VERIFIED
