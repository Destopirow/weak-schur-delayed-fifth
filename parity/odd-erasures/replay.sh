#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
python3 verify_witness.py
python3 prefix.py 134 67 "$tmp/odd-134-e1.cnf"
python3 adaptive.py 105 1 "$tmp/overlap-105-e1.cnf"
python3 -B template104.py "$tmp"
python3 -B count_overlap104.py
gzip_or_plain() {
  if test -r "$1.rup"; then cat "$1.rup"; else gzip -dc "$1.rup.gz"; fi
}
run_proof() {
  local formula=$1 proof=$2
  gzip_or_plain "$proof" | "${DRAT_TRIM:-drat-trim}" "$formula" -I -w -U >"$tmp/last.log"
  tr -d '\r' <"$tmp/last.log" | grep '^s VERIFIED'
}
for stem in odd-134-e1 overlap-105-e1 template-104-A template-104-B; do
  cmp "$tmp/$stem.cnf" "proof/$stem.cnf"
  run_proof "$tmp/$stem.cnf" "proof/$stem"
done
python3 -B two_erasure_chunks.py two-erasure-assumptions.txt "$tmp/two"
for f in "$tmp"/two/*.cnf; do
  n=$(basename "$f" .cnf)
  printf '%s: ' "$n"
  run_proof "$f" "two-proof/$n"
done
echo ODDS_ERASURE_REPLAY_VERIFIED
