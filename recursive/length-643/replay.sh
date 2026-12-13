#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ "$#" != 1 ]]; then
    echo "Usage: bash replay.sh /path/to/ordered/proof-643-parts" >&2
    exit 2
fi
parts="$(realpath "$1")"
sha256sum -c SHA256SUMS
(cd "$parts" && sha256sum -c SHA256SUMS-PARTS)
tmp="$(mktemp -d)"
trap 'rm -r "$tmp"' EXIT
cat "$parts"/part-* > "$tmp/proof.gz"
echo "88683bfafbc4423c9c7da5c4e871a6eb09c5fd3ca69919b67ec8f3b8ae82a2fb  $tmp/proof.gz" | sha256sum -c
gzip -dc instance.json.gz > "$tmp/instance.json"
echo "77cb9e8ae92e2d61507f4239c1f583c7c7a18f5b2eff03b32b3bd2c18a5d0d8b  $tmp/instance.json" | sha256sum -c
env -u PYTHONOPTIMIZE python3 -B check_events.py "$tmp/instance.json"
env -u PYTHONOPTIMIZE python3 -B twig_cert.py "$tmp/instance.json" "$tmp/input.cnf"
echo "34aa763ffa2ec772d412edd563817a1cd686955e0df8d238d7e2397f0e735525  $tmp/input.cnf" | sha256sum -c
gzip -dc "$tmp/proof.gz" | "${DRAT_TRIM:-drat-trim}" "$tmp/input.cnf" -I -w -U | tee "$tmp/result"
grep -q 's VERIFIED' "$tmp/result"
