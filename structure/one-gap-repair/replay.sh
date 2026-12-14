#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
python3 -B verify_data.py
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
for n in 120 128; do for i in 0 1 2 3;do
 k=$(((n-120)/8))
 p="repaint-x-$n-1-$i-$k"
 if [ -d "proof/$p" ]; then cat proof/"$p"/part-*;
 else cat proof/"$p.rup.gz"; fi | gzip -dc | "${DRAT_TRIM:-drat-trim}" proof/"$p.cnf" -I -w -U >"$tmp/$p.log"
 tr -d '\r' <"$tmp/$p.log" | grep -xF 's VERIFIED'
done;done
echo ONE_GAP_REPAIR_HORIZONS_VERIFIED
