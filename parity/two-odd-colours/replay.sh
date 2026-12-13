#!/usr/bin/env bash
set -euo pipefail
checker="$(realpath "${1:?usage: bash replay.sh /path/to/drat-trim}")"
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp="$(mktemp -d)"
trap 'rm -r "$tmp"' EXIT
env -u PYTHONOPTIMIZE python3 -B interval98.py "$tmp/oddinterval98.cnf" witness-98.txt >"$tmp/witness"
cmp "$tmp/witness" witness-133.txt
cat FORMULAS.sha256 | (cd "$tmp"; sha256sum -c)
gzip -dc oddinterval98.rup.gz >"$tmp/proof.rup"
"$checker" "$tmp/oddinterval98.cnf" "$tmp/proof.rup" -I -U | tee "$tmp/verification"
tr -d '\r' <"$tmp/verification" | grep -Fx 's VERIFIED' > /dev/null
