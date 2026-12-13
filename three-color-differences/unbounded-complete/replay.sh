#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
mkdir -p out logs
gzip -dc pack-rays.gz >out/pack-rays
echo '19969b3aaa890725b565dca2a5d00660acdf74f700cc2f628cc35078a93c8e55  out/pack-rays' | sha256sum -c
for x in doublepacket translate_fast tworays sixrays; do
    "${CXX:-g++}" -std=c++17 -O3 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all "src/$x.cc" -o "out/$x"
done
for x in tworays sixrays translate_fast doublepacket; do
    echo "Enumerating $x"
    "out/$x" <out/pack-rays >"out/$x.raw" 2>"logs/$x"
done
test ! -s out/tworays.raw
test ! -s out/sixrays.raw
grep -Eq 'done 0 bad 0 sec' logs/tworays
grep -Eq 'done 6 bad 0 sec' logs/sixrays
grep -Eq 'done 559 bad 209 sec' logs/translate_fast
grep -Eq 'lines 3272359 .*done 4211 bad 893 sec' logs/doublepacket
test "$(wc -l <out/translate_fast.raw)" -eq 209
test "$(wc -l <out/doublepacket.raw)" -eq 3273252
echo 'c130f526ca82dc42fb1fab4f949841b5cd72e0e4b6ba6b37b9a9f08188b784ae  out/doublepacket.raw' | sha256sum -c
env -u PYTHONOPTIMIZE python3 -B verification/split_pure_geometry.py out/doublepacket.raw out/generated
test "$(wc -l <out/generated.fixed)" -eq 893
test "$(wc -l <out/generated.pencil)" -eq 6439
echo 'fc72b84a5f1cc701b940679d13282db5a2b4922c8f39ac24a22682a5c176f905  out/generated.fixed' | sha256sum -c
echo '699333d41bfbdb0463518cf54b1df1d85c5081780c4864349daa7a953ac6b3fb  out/generated.pencil' | sha256sum -c
env -u PYTHONOPTIMIZE python3 -B src/dpfilter.py out/doublepacket.raw out/reference
cmp out/generated.fixed out/reference.fixed
cmp out/generated.pencil out/reference.pencil
env -u PYTHONOPTIMIZE python3 -B verification/check_pure_geometries.py out/generated.fixed out/translate_fast.raw
env -u PYTHONOPTIMIZE python3 -B src/familyreplay.py out/generated.pencil logs/translate_fast | tee logs/colour-pencils
if [[ "${1:-}" == "--independent-pencils" ]]; then
    env -u PYTHONOPTIMIZE PYTHONPATH="$PWD/src" python3 -B verification/check_pure_pencils.py out/generated.pencil | tee logs/independent-pencils
fi
echo 'Nonsingleton cases verified.'
