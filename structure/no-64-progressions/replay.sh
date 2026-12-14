#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
: "${DRAT_TRIM:=drat-trim}"
c++ -O3 -std=c++17 -ftrapv ../../parity/delayed-fifth-even/supports.cc -o "$tmp/supports"
for p in 62 63 65 66; do
    mkdir -p "$tmp/pairs$p"
    "$tmp/supports" "$p" 4 16 "$tmp/pairs$p" >"$tmp/group$p"
done
python3 -B eliminate64.py --report "$tmp/placements.txt"
cmp "$tmp/placements.txt" data/placements.txt
for tag in code62-61 ap64three-8 ap64three-10 ap64three-11 ap64pairs;do
    python3 -B build64.py "$tag" "$tmp" "$tmp/$tag.cnf"
    if [ -d "proof/$tag" ];then
       LC_ALL=C cat "proof/$tag"/part-* >"$tmp/$tag.rup.gz"
       grep "  $tag.rup.gz$" "$here/proof/CONCAT-SHA256SUMS" | (cd "$tmp";sha256sum -c -)
       tape="$tmp/$tag.rup.gz"
    else
       tape="$here/proof/$tag.rup.gz"
    fi
    gzip -dc "$tape" | "$DRAT_TRIM" "$tmp/$tag.cnf" -I -w -U >"$tmp/$tag.log"
    tr -d '\r' <"$tmp/$tag.log"|grep -xF 's VERIFIED'
done
(cd "$tmp";sha256sum -c "$here/FORMULAS-SHA256SUMS")
echo AP64_GLOBAL_EXCLUSION_VERIFIED
