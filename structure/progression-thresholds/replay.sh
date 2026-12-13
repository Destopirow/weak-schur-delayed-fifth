#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
: "${DRAT_TRIM:=drat-trim}"
parity=../../parity
c++ -O3 -std=c++17 -ftrapv "$parity/delayed-fifth-even/supports.cc" -o "$tmp/supports"
for p in 63 64; do
  mkdir -p "$tmp/pairs$p"
  "$tmp/supports" "$p" 4 16 "$tmp/pairs$p" >"$tmp/group$p"
done
python3 -B emit_code_63_61.py "$tmp/group63" "$tmp/code63-61.cnf"
python3 -B emit_corners.py "$tmp/group64" "$tmp/corners.cnf"
(cd "$tmp";sha256sum -c "$here/FORMULAS-SHA256SUMS")
for tag in code63-61 corners; do
  LC_ALL=C cat "proof/$tag"/part-* >"$tmp/$tag.rup.gz"
done
(cd "$tmp";sha256sum -c "$here/proof/CONCAT-SHA256SUMS")
for tag in code63-61 corners; do
  gzip -dc "$tmp/$tag.rup.gz" | "$DRAT_TRIM" "$tmp/$tag.cnf" -I -w -U >"$tmp/$tag.log"
  tr -d '\r' <"$tmp/$tag.log"|grep '^s VERIFIED'
done
python3 -B eliminate.py --report "$tmp/placements.txt"
cmp "$tmp/placements.txt" data/placements.txt
gzip -dc "$parity/two-odd-colours/even-66-catalogue.txt.gz" >"$tmp/prefixes"
c++ -O3 -std=c++17 -ftrapv "$parity/even-prefix-extremizers/gapcodes.cc" -o "$tmp/gapcodes"
"$tmp/gapcodes" 60 <"$tmp/prefixes" >"$tmp/codes"
python3 -B count_194_195.py "$tmp/prefixes" "$tmp/codes" |tee "$tmp/checked-counts"
cmp <(head -2 "$tmp/checked-counts") <(head -2 data/counts.log)
echo GLOBAL_PROGRESSION_THRESHOLDS_VERIFIED
