#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
job=$(mktemp -d)
cat "$here"/proofs/part-* > "$job/proofs.tar"
cd "$job"
sha256sum -c "$here/ARCHIVE-SHA256"
tar -xf proofs.tar
for pair in 01 02 03 04 12 13 14 23 24 34 20-bound; do
  if [ "$pair" = 20-bound ]; then
    python3 -B "$here/guard_cert.py" 20 problem.cnf
    file=protect-20-3
  else
    python3 -B "$here/dualcatalog.py" "${pair:0:1}" "${pair:1:1}" problem.cnf
    file=dual207-$pair
    [ "$pair" != 02 ] || file=$file-sym
  fi
  gzip -dc "$file.core.gz" | "${DRAT:-drat-trim}" problem.cnf -I -w -U > "$file.log"
  grep -q 's VERIFIED' "$file.log"
  grep -q '0 RAT lemmas' "$file.log"
  printf 'VERIFIED %s\n' "$file"
done
printf 'Proof logs: %s\n' "$job"
