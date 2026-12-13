#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
env -u PYTHONOPTIMIZE python3 -B verify_witness.py
tmp="$(mktemp -d)"
trap 'rm -r "$tmp"' EXIT
"${CXX:-g++}" -O3 -std=c++17 -ftrapv wheelhorizon.cc -o "$tmp/main"
"${CXX:-g++}" -O3 -std=c++17 -ftrapv independent.cc -o "$tmp/independent"
"${CXX:-g++}" -O3 -std=c++17 -ftrapv wheelfitall.cc -o "$tmp/one-exception"
"${CXX:-g++}" -O3 -std=c++17 -ftrapv independent_relaxed.cc -o "$tmp/relaxed-independent"
for impl in main independent; do
    "$tmp/$impl" 202 0 <palettes.txt | tee "$tmp/result"
    grep -q '^UNSAT 202 0 6365971 ' "$tmp/result"
done
"$tmp/independent" 201 0 scan <palettes.txt | tee "$tmp/result"
grep -q '^SAT 201 0 220 109 0 ' "$tmp/result"
grep -q '^TOTAL 201 0 6365971 1 ' "$tmp/result"
"$tmp/independent" 135 3 <palettes.txt | tee "$tmp/result"
grep -q '^UNSAT 135 3 64584 ' "$tmp/result"
"$tmp/independent" 134 3 scan <palettes.txt | tee "$tmp/result"
grep -q '^SAT 134 3 263 1 55 ' "$tmp/result"
grep -q '^TOTAL 134 3 64584 1 ' "$tmp/result"
for n in 202 203; do
    "$tmp/one-exception" "$n" 1 208 415 <palettes.txt >"$tmp/result"
    grep -q "^FINISHED $n 1 208 415 6365971 " "$tmp/result"
    if [[ "$n" = 202 ]]; then
        "$tmp/relaxed-independent" "$n" <palettes.txt >"$tmp/independent-result"
        grep -Fx 'FOUND 202 220 109 0 202' "$tmp/result"
        test "$(grep -c '^FOUND ' "$tmp/result")" -eq 1
        grep -Fx 'FOUND 202 220 109 0 202' "$tmp/independent-result"
        grep -q '^TOTAL 202 6365971 1 ' "$tmp/independent-result"
    else
        if grep -q '^FOUND ' "$tmp/result"; then exit 1; fi
        if [[ "${WS5_DIRECT_203:-0}" = 1 ]]; then
            "$tmp/relaxed-independent" "$n" <palettes.txt >"$tmp/independent-result"
            grep -q '^TOTAL 203 6365971 0 ' "$tmp/independent-result"
        fi
    fi
done
env -u PYTHONOPTIMIZE python3 -B independent_count.py
