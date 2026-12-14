#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c ASSET-SHA256SUMS
tmp="$(mktemp -d)"
trap 'rm -f "$tmp/box" "$tmp/W59.tbl"; rmdir "$tmp"' EXIT
${CXX:-g++} -O3 -std=c++17 -march=native box_explicit.cc -o "$tmp/box"
"$tmp/box" 59 16 18 600000000 > "$tmp/W59.tbl"
cmp W59.tbl "$tmp/W59.tbl"
python3 -B compare_formula.py .
out="$(gzip -dc s59-69-0.rup.gz | "${DRAT_TRIM:-drat-trim}" s59-69-0.cnf -I -w -U)"
printf '%s\n' "$out"
grep -q 's VERIFIED' <<< "$out"
