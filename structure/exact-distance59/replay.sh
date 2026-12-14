#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c ASSET-SHA256SUMS
tmp="$(mktemp -d)"
trap 'rm -f "$tmp/box" "$tmp/W59.tbl"; rmdir "$tmp"' EXIT
${CXX:-g++} -O3 -std=c++17 -march=native ../no-61-progression-208/box_explicit.cc -o "$tmp/box"
"$tmp/box" 59 16 18 600000000 > "$tmp/W59.tbl"
cmp W59.tbl "$tmp/W59.tbl"
python3 -B compare_formula.py . 61
python3 -B verify_lower.py
out="$(gzip -dc s59-61-0.rup.gz | "${DRAT_TRIM:-drat-trim}" s59-61-0.cnf -I -w -U)"
printf '%s\n' "$out"
grep -q 's VERIFIED' <<< "$out"
