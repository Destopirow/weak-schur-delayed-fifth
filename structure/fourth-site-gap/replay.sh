#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
src=$PWD
sha256sum -c SHA256SUMS
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
mkdir -p "$work/logs"
c++ -std=c++17 -O3 -march=native -ftrapv src/punctured_case.cc -o "$work/census"
"$work/census" 104 4 10 127 5900000000 > "$work/logs/punctured-case-4"
grep -E '^bin|^count' "$work/logs/punctured-case-4" > "$work/local-table"
diff <(grep -E '^bin|^count' reference/punctured-case-4) "$work/local-table"
(cd "$work"; python3 -B "$src/src/puncture_bridge.py" 4 > bridge) 
cmp "$work/bridge" reference/bridge-4
python3 -B verify_projection.py
for i in 0 1 2 3; do
 gzip -dc proof/half-4-"$i".rup.gz | "${DRAT_TRIM:-drat-trim}" proof/half-4-"$i".cnf -I -w -U > "$work/check-$i"
 tr -d '\r' < "$work/check-$i" | grep -xF 's VERIFIED'
done
echo FOURTH_SITE_GAP_VERIFIED
