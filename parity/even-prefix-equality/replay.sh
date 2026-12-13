#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
: "${DRAT_TRIM:=drat-trim}"
mkdir -p "$tmp/pairs"
if [ ! -d proofs ]; then
    bash download-proofs.sh "$tmp"
    proofdir="$tmp/proofs"
else
    proofdir="$here/proofs"
fi
(cd "$proofdir";sha256sum -c "$here/PROOFS-SHA256SUMS")
g++ -O3 -std=c++17 -ftrapv ../delayed-fifth-even/supports.cc -o "$tmp/supports"
"$tmp/supports" 65 4 16 "$tmp/pairs" >"$tmp/groups65.txt"
cmp "$tmp/groups65.txt" ../delayed-fifth-even/data/groups65.txt
python3 -B emit190.py "$tmp/groups65.txt" "$tmp"
(cd "$tmp";sha256sum -c "$here/FORMULAS-SHA256SUMS")
for i in 0 1 2 3 4 5 6; do
    f="evenlook-190-65-$i"
    gzip -dc "$proofdir/$f.core.gz" | "$DRAT_TRIM" "$tmp/$f.cnf" -I -w -U >"$tmp/$f.log"
    tr -d '\r' <"$tmp/$f.log" | grep '^s VERIFIED'
done
echo EVEN_PREFIX_EQUALITY_FULLY_VERIFIED
