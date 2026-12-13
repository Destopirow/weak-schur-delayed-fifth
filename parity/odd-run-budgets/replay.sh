#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${DRAT_TRIM:=drat-trim}"
export DRAT_TRIM
here=$PWD
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
bash ../five-odd-runs/replay.sh
g++ -O3 -std=c++17 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all enumerate.cc -o "$tmp/enumerate"
g++ -O3 -std=c++17 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all count.cc -o "$tmp/count"
for pair in 134:3 135:3 152:4 153:4 164:6 165:6; do
    IFS=: read -r n r <<<"$pair"
    if [ "$r" = 6 ]; then
      "$tmp/enumerate" "$n" "$r" ../five-odd-runs/proof/blocks159.cores >"$tmp/candidates.$n"
    else
      "$tmp/enumerate" "$n" "$r" >"$tmp/candidates.$n"
    fi
    if [ "$n" = 135 ]; then
      test ! -s "$tmp/candidates.$n"
      continue
    fi
    python3 -B check_coverage.py "$n" "proof/blocks$n.cores" "proof/blocks$n.good" "$tmp/candidates.$n" "$tmp/blocks$n.cnf"
    if [ "$n" != 134 ]; then
      gzip -dc "proof/blocks$n.rup.gz" | "$DRAT_TRIM" "$tmp/blocks$n.cnf" -I -w -U >"$tmp/blocks$n.log"
      tr -d '\r' <"$tmp/blocks$n.log" |grep '^s VERIFIED'
    fi
done
(cd "$tmp";sha256sum -c "$here/FORMULAS-SHA256SUMS")
gzip -dc ../two-odd-colours/even-66-catalogue.txt.gz >"$tmp/seeds"
"$tmp/count" "$tmp/seeds"
echo FIRST_SIX_RUN_BUDGETS_VERIFIED
