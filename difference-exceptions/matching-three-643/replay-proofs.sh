#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
archive=$(cd "${1:?Usage: bash replay-proofs.sh PATH-TO-EXTRACTED-ARCHIVE}" && pwd)
tmp=$(mktemp -d)
(cd "$archive"; sha256sum -c SHA256SUMS)
cat "$archive"/proofs/part-* > "$tmp/proofs.tar"
(cd "$tmp"; sha256sum -c "$archive/ARCHIVE-SHA256"; tar xf proofs.tar)
cd "$here"
for j in 0 282 564 846 1128; do
  stem=broad7-643-$j-282
  python3 -B src/independent_cnf.py "$j" "$tmp/input.cnf"
  gzip -dc "$tmp/$stem.core.gz" |
    "${DRAT:-drat-trim}" "$tmp/input.cnf" -I -w -U > "$tmp/$stem.log"
  grep -q 's VERIFIED' "$tmp/$stem.log"
  grep -q '0 RAT lemmas' "$tmp/$stem.log"
  echo "VERIFIED $stem"
done
echo "Certificate check logs: $tmp"
