#!/usr/bin/env bash
set -euo pipefail
checker="$(realpath "${1:?usage: bash replay.sh /path/to/drat-trim}")"
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp="$(mktemp -d)"
trap 'rm -r "$tmp"' EXIT
env -u PYTHONOPTIMIZE python3 -B check.py "$tmp" | tee "$tmp/counts"
cmp "$tmp/counts" COUNTS.txt
cat FORMULAS.sha256 | (cd "$tmp"; sha256sum -c)
for k in 3 4; do
    gzip -dc "oddsmall$k.rup.gz" >"$tmp/proof"
    "$checker" "$tmp/oddsmall$k.cnf" "$tmp/proof" -I -U | tr -d '\r' | tee "$tmp/log"
    grep -Fx 's VERIFIED' "$tmp/log" >/dev/null
done
