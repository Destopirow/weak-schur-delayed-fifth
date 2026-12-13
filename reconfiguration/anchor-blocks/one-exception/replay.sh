#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
job=$(mktemp -d)
cat "$here"/proofs/part-* > "$job/proofs.tar"
cd -- "$job"
sha256sum -c "$here/ARCHIVE-SHA256"
tar -xf proofs.tar
while read -r ij split; do
  name=subnear207-1-$ij
  [ "$split" = - ] || name=subsplit207-$ij-$split
  python3 -B "$here/encode.py" "${ij:0:1}" "${ij:1:1}" "$split" problem.cnf
  gzip -dc "$name.core.gz" |
    "${DRAT:-drat-trim}" problem.cnf -I -w -U > "$name.log"
  grep -q 's VERIFIED' "$name.log"
  grep -q '0 RAT lemmas' "$name.log"
  printf 'VERIFIED %s\n' "$name"
done <<'CASES'
01 -
02 0
02 2
03 -
04 -
12 -
13 -
14 -
23 -
24 -
34 -
CASES
printf 'Proof logs: %s\n' "$job"
