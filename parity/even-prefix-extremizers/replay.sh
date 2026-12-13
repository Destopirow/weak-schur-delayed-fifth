#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${DRAT_TRIM:=drat-trim}"
here="$PWD"; tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
gzip -dc ../two-odd-colours/even-66-catalogue.txt.gz >"$tmp/seed.txt"
python3 -B emit.py ../two-odd-colours/even-66-catalogue.txt.gz "$tmp/normal-form.cnf"
echo "ba5e0bff1b5e1f71954fde0faed31566fae3aaf74f868cbb17b8f6ff3dfb02ed  $tmp/normal-form.cnf" |sha256sum -c
LC_ALL=C cat proof/parts/part-* >"$tmp/normal-form.rup.gz"
(cd "$tmp";sha256sum -c "$here/proof/CONCAT-SHA256SUMS")
gzip -dc "$tmp/normal-form.rup.gz" | "$DRAT_TRIM" "$tmp/normal-form.cnf" -I -w -U >"$tmp/proof.log"
tr -d '\r' <"$tmp/proof.log"|grep '^s VERIFIED'
python3 -B gapsmall_audit.py
for s in gapcodes count_independent; do
  g++ -O3 -std=c++17 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all "$s.cc" -o "$tmp/$s"
done
"$tmp/gapcodes" 61 <"$tmp/seed.txt" >"$tmp/gap61.txt"
test ! -s "$tmp/gap61.txt"
"$tmp/gapcodes" 60 <"$tmp/seed.txt" >"$tmp/gap60.txt"
python3 -B pairs.py "$tmp/seed.txt" "$tmp/gap60.txt" "$tmp/cores.txt"
"$tmp/count_independent" data/bridge.stats data/bridge.var "$tmp/seed.txt" "$tmp/cores.txt"
echo EVEN_EXTREMIZERS_FULLY_VERIFIED
