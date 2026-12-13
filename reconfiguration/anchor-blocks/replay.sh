#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
work=$(mktemp -d)
for n in 207 208; do
  for ij in 01 02 03 04 12 13 14 23 24 34; do
    prefix=pin208
    [ "$n" != 207 ] || prefix=subrigid-207
    python3 -B encode.py "$n" "${ij:0:1}" "${ij:1:1}" "$work/instance.cnf"
    gzip -dc "proofs/$prefix-$ij.core.gz" |
      "${DRAT:-drat-trim}" "$work/instance.cnf" -I -w -U > "$work/$n-$ij.log"
    grep -q "s VERIFIED" "$work/$n-$ij.log"
    grep -q "0 RAT lemmas" "$work/$n-$ij.log"
    printf 'Verified n=%s blocks %s\n' "$n" "$ij"
  done
done
printf 'Proof logs: %s\n' "$work"
