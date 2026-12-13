#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
: "${DRAT_TRIM:=drat-trim}"; export DRAT_TRIM
if [ "${VERIFY_PREREQUISITE:-1}" = 1 ]; then
    bash ../../reconfiguration/closed-196-prefix/replay.sh
fi
g++ -O3 -std=c++17 -ftrapv ../../parity/delayed-fifth-even/supports.cc -o "$tmp/supports"
bash download-proofs.sh "$tmp"
for p in 63 64; do
   mkdir -p "$tmp/pairs$p"
   "$tmp/supports" "$p" 4 16 "$tmp/pairs$p" >"$tmp/group$p"
   python3 -B emit.py "$p" "$tmp/group$p" "$tmp/case$p.cnf"
   gzip -dc "$tmp/proofs/case$p.rup.gz" | "$DRAT_TRIM" "$tmp/case$p.cnf" -I -w -U >"$tmp/log$p"
   tr -d '\r' <"$tmp/log$p"|grep -xF 's VERIFIED'
done
python3 -B code_bound.py "$tmp/group64" "$tmp/code64.cnf" proof/center64-60.word
gzip -dc proof/center64-61.rup.gz | "$DRAT_TRIM" "$tmp/code64.cnf" -I -w -U >"$tmp/code64.log"
tr -d '\r' <"$tmp/code64.log"|grep -xF 's VERIFIED'
python3 -B code_bound_63.py "$tmp/group63" "$tmp/code63.cnf"
LC_ALL=C cat proof/code63/part-* >"$tmp/code63.rup.gz"
(cd "$tmp";sha256sum -c "$here/proof/CODE63-SHA256SUMS")
gzip -dc "$tmp/code63.rup.gz" | "$DRAT_TRIM" "$tmp/code63.cnf" -I -w -U >"$tmp/code63.log"
tr -d '\r' <"$tmp/code63.log"|grep -xF 's VERIFIED'
(cd "$tmp";sha256sum -c "$here/FORMULAS-SHA256SUMS")
echo MONOCHROMATIC_INTERVAL_196_VERIFIED
