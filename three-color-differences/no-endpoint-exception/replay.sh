#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
tmp=$(mktemp -d)
gzip -dc "$here/ten-words.gz" >"$tmp/words"
python3 -B "$here/src/audit_dyads.py" "$here/src"
python3 -B "$here/src/audit_words.py" "$tmp/words"
if [[ ${1-} == --full ]]; then
 "${CXX:-g++}" -O3 -std=c++17 -ftrapv "$here/src/tenfull.cc" -o "$tmp/tenfull"
 "$tmp/tenfull" | sed '$s/ [^ ]*$//' >"$tmp/fresh-words"
 cmp "$tmp/words" "$tmp/fresh-words"
 echo 'Full colour-word enumeration agrees.'
fi
