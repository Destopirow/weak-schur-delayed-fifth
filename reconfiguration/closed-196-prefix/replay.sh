#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
: "${DRAT_TRIM:=drat-trim}"
parity=../../parity
mkdir -p "$tmp/pairs"
g++ -O3 -std=c++17 -ftrapv "$parity/delayed-fifth-even/supports.cc" -o "$tmp/supports"
"$tmp/supports" 65 4 16 "$tmp/pairs" >"$tmp/groups65.txt"
cmp "$tmp/groups65.txt" "$parity/delayed-fifth-even/data/groups65.txt"
gzip -dc "$parity/two-odd-colours/even-66-catalogue.txt.gz" >"$tmp/seed"
python3 -B emit.py 65 "$tmp/groups65.txt" "$tmp/wp65.cnf"
python3 -B emit.py 66 "$tmp/seed" "$tmp/wp66.cnf"
python3 -B emit.py 66 "$tmp/seed" "$tmp/domains66.cnf" --domains data/domains.txt --witnesses data/witnesses.txt
(cd "$tmp";sha256sum -c "$here/FORMULAS-SHA256SUMS")
for s in middle-65 middletail middledom; do
    LC_ALL=C cat "proof/$s"/part-* >"$tmp/$s.rup.gz"
done
(cd "$tmp";sha256sum -c "$here/proof/CONCAT-SHA256SUMS")
for e in wp65:middle-65 wp66:middletail domains66:middledom; do
    IFS=: read -r f p <<<"$e"
    gzip -dc "$tmp/$p.rup.gz" | "$DRAT_TRIM" "$tmp/$f.cnf" -I -w -U >"$tmp/$f.log"
    tr -d '\r' <"$tmp/$f.log"|grep -xF 's VERIFIED'
done
g++ -O3 -std=c++17 -ftrapv "$parity/even-prefix-extremizers/gapcodes.cc" -o "$tmp/gapcodes"
"$tmp/gapcodes" 60 <"$tmp/seed" >"$tmp/suffix"
python3 -B structure.py "$tmp/seed" "$tmp/suffix" "$tmp/skeletons"
python3 -B pack.py data/domains.txt "$tmp/out"
echo "ce64d838cba6cecb09888bdcc481279810c9fc5fd37eb94ce09cabd9ca98d16f  $tmp/out/middlepoly.hg" | sha256sum -c
g++ -O3 -std=c++17 -ftrapv count.cc -o "$tmp/count"
g++ -O3 -std=c++17 -ftrapv weight.cc -o "$tmp/weight"
"$tmp/count" <"$tmp/out/middlepoly.hg" | tee "$tmp/count.log"
grep -xF 'total 5811834458136097782 labelled 697420134976331733840' "$tmp/count.log"
for i in 0 1 2 3 4 5; do
    "$tmp/weight" "$i" <"$tmp/out/middlepoly.hg" >"$tmp/out/middleweight$i"
done
(cd "$tmp";python3 -B "$here/distributions.py")
cmp "$tmp/out/middledist.json" data/distributions.json
if [ "${SLOW_INDEPENDENT_COUNT:-0}" = 1 ]; then
    g++ -O3 -std=c++17 -ftrapv independent_count.cc -o "$tmp/independent"
    "$tmp/independent" "$tmp/seed" "$tmp/suffix" "$tmp/skeletons" | tee "$tmp/independent.log"
    grep -F 'INDEPENDENT_TOTAL 5811834458136097782 LABELLED 697420134976331733840' "$tmp/independent.log"
fi
echo CLOSED_196_PREFIX_COMPONENT_VERIFIED
