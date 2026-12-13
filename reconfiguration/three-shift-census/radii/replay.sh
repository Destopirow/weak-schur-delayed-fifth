#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
t=$(mktemp -d)
python3 -B verify.py
while read -r name cutoff; do
  python3 -B satradius.py "$name" "$cutoff" "$t/instance.cnf"
  gzip -dc "proofs/satradius-$name.core.gz" |
    "${DRAT:-drat-trim}" "$t/instance.cnf" -I -w -U > "$t/$name.log"
  grep -q 's VERIFIED' "$t/$name.log"
  grep -q '0 RAT lemmas' "$t/$name.log"
  echo "VERIFIED $name $cutoff"
done <<'CASES'
any 6
all 27
CASES
