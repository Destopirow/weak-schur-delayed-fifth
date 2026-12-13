#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
base="$PWD"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
: "${DRAT_TRIM:=drat-trim}"
g++ -O3 -std=c++17 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all enumerate.cc -o "$tmp/enumerate"
g++ -O3 -std=c++17 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all count.cc -o "$tmp/count"
for n in 158 159; do
    "$tmp/enumerate" "$n" >"$tmp/candidates.$n"
    python3 -B check_coverage.py "$n" "proof/blocks$n.cores" "proof/blocks$n.good" "$tmp/candidates.$n" "$tmp/blocks$n.cnf"
    gzip -dc "proof/blocks$n.rup.gz" | "$DRAT_TRIM" "$tmp/blocks$n.cnf" -I -w -U >"$tmp/blocks$n.log"
    tr -d '\r' <"$tmp/blocks$n.log" |grep '^s VERIFIED'
done
(cd "$tmp"; sha256sum -c "$base/FORMULAS-SHA256SUMS")
gzip -dc ../two-odd-colours/even-66-catalogue.txt.gz >"$tmp/even-seeds"
"$tmp/count" "$tmp/even-seeds"
echo FIVE_ODD_RUNS_FULLY_VERIFIED
