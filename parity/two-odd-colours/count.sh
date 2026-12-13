#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp="$(mktemp -d)"
trap 'rm -r "$tmp"' EXIT
env -u PYTHONOPTIMIZE python3 -B overlap_count.py >"$tmp/overlap"
cmp "$tmp/overlap" COUNT-98.txt
gzip -dc even-66-catalogue.txt.gz >"$tmp/even"
gzip -dc polynomials.tsv.gz >"$tmp/reference.tsv"
env -u PYTHONOPTIMIZE python3 -B catalogue.py "$tmp/even" >"$tmp/masks"
"${CXX:-g++}" -O3 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=all independent_poly.cc -o "$tmp/independent"
"$tmp/independent" <"$tmp/masks" >"$tmp/independent.tsv"
cmp "$tmp/independent.tsv" "$tmp/reference.tsv"
env -u PYTHONOPTIMIZE python3 -B tally.py "$tmp/independent.tsv" | tee "$tmp/tally"
cmp "$tmp/tally" COUNTS.txt
