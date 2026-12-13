#!/usr/bin/env bash
# Standalone regeneration of the new 29-point obstruction.
set -euo pipefail
cd "$(dirname "$0")"
d="$PWD"; scratch="${1:-$(mktemp -d)}"
mkdir -p "$scratch"; cd "$scratch"
if test -e out || test -e logs; then echo "Use an empty scratch directory" >&2; exit 2; fi
mkdir out logs
echo "Working directory: $PWD"
export LC_ALL=C PYTHONHASHSEED=0
py(){ python3 -B "$d/src/$1.py" "${@:2}"; }
flags=(-O3 -std=c++17 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all)
compile(){ "${CXX:-g++}" "${flags[@]}" "${@:3}" "$d/src/$1.cc" -o "out/$2"; }
verify() { grep -Eq "$2" "logs/$1"; }
verify_last() { tail -n 1 "logs/$1" | grep -E "$2"; }

# The companion packages establish the endpoint dichotomy and two-dyad
# lemma; this stage regenerates the raw 9/10-packet word catalogues.
for name in tenfull nearten; do
    compile "$name" "$name"
    out/"$name" >"logs/$name"
done
[[ $(grep -c '^candidate ' logs/tenfull) = 2740 ]]
[[ $(grep -c '^candidate ' logs/nearten) = 192817 ]]
py matchtypes >logs/matchtypes
[[ $(wc -l <out/ten-types) = 54 ]]
echo 'Catalogues regenerated.'

# Exceptional packets.
py enine >logs/enine
py eneed >logs/eneedbase
for name in eneed ecol; do compile "$name" "$name"; done
out/eneed <out/eneed.in >out/eneed.lst 2>logs/eneed
out/ecol out/enine.lst <out/eneed.lst >out/ecol.lst 2>logs/ecol
test ! -s out/ecol.lst
verify ecol '^0 1292 0 282178 0 0$'
verify ecol '^1 18399 0 1010605 0 0$'
echo 'Exceptional ten-packet branch verified.'

# Matched packets with one, two or three chains.
py contactword >logs/contactword
py tenchain >logs/tenchain
py packetpairs >logs/packetpairs
py reportpacket >logs/reportpacket
for name in packet3 packetcheck; do compile "$name" "$name"; done
py packetline >logs/packetline
python3 "$d/verification/check_packets.py"
for i in {2..9}; do
    out/packet3 <"out/surplus-$i.in" >"out/rank3-$i.lst" 2>"logs/projection-$i"
    for p in rank3 line3; do
        out/packetcheck "out/surplus-$i.in" 15 <"out/$p-$i.lst" >"out/$p-$i.res" 2>"logs/check-$p-$i"
        test ! -s "out/$p-$i.res"
        verify "check-$p-$i" '^[0-9]+ [0-9]+ [0-9]+ 0 '
    done
done
echo 'All one-to-three-chain branches verified.'

# Matched packets with four or five chains.
py starpairs >logs/starpairs
py starmatch >logs/starmatch
[[ $(wc -l <out/starmatch.lst) = 700 ]]
for name in starbase starline starflat starclose starturbo; do compile "$name" "$name"; done
compile starflat starfourchain2 -DFOUR
compile starclose starclose4 -DFOUR
# starturbo reads only the lengths and prescribed edge word.
awk 'NR<=2 {gsub(/,/," ",$1); print (NR==1?5:4), $1, $2 > ("out/word-" NR)}' out/ten-types
checkrun() {
    local name=$1 label=$2 count=$3 input=$4
    out/starturbo "out/word-$label" <"out/$input.lst" >"out/$name.res" 2>"logs/$name"
    test ! -s "out/$name.res"
    verify_last "$name" "^end $count [0-9]+ [0-9]+ [0-9]+ [0-9]+ 0 "
}
out/starfourchain2 - 0 0 <out/stars.txt >out/starfourchain2.lst 2>logs/starfourchain2
out/starclose4 <out/starfourchain2.lst >out/starfourclose.lst 2>logs/starfourclose
verify_last starfourclose '^end 610591 4521796 0 1 '
sort -S 90M --parallel=1 -u out/starfourclose.lst >out/starfouruniq.lst
checkrun starturbo4 2 3120670 starfouruniq
out/starbase <out/stars.txt >out/stars2.lst 2>logs/starbase2
[[ $(grep -c '^S 2 ' out/stars2.lst) = 14446 && $(grep -c '^T ' out/stars2.lst) = 37244 ]]
out/starline out/stars2.lst <out/stars.txt >out/starline2.lst 2>logs/starline2
out/starflat out/starmatch.lst 0 700 extra <out/stars.txt >out/starmatching.lst 2>logs/starmatching
out/starclose <out/starmatching.lst >out/starmatchclose.lst 2>logs/starmatchclose
out/starclose <out/starline2.lst >out/starline5close.lst 2>logs/starline5close
verify_last starmatchclose '^end 793250 1560074 0 20 '
verify_last starline5close '^end 179586 180639 0 20 '
sort -S 90M --parallel=1 -u out/starmatchclose.lst out/starline5close.lst >out/starline5uniq.lst
checkrun starturbo5a 1 1277821 starline5uniq
phase() {
    local lo=$1 hi=$2 id=$3 prev=$4 count=$5
    out/starflat out/stars2.lst "$lo" "$hi" <out/stars.txt >"out/starflat2-$lo.lst" 2>"logs/starflat2-$lo"
    verify "starflat2-$lo" '^final '
    out/starclose <"out/starflat2-$lo.lst" >"out/ray$id.lst" 2>"logs/ray$id"
    verify_last "ray$id" '^end [0-9]+ [0-9]+ 0 20 '
    sort -S 90M --parallel=1 -u "out/ray$id.lst" | comm -23 - "out/$prev.lst" >"out/set$id.lst"
    checkrun "starturbo$id" 1 "$count" "set$id"
    sort -mu "out/$prev.lst" "out/set$id.lst" >"out/total$id.lst"
}
phase 45 7300 5b starline5uniq 83700
phase 7300 14491 5c total5b 184778
sha256sum -c "$d/DERIVED-SHA256SUMS"
echo "ALL_BRANCHES_VERIFIED"
