#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
if [[ $# -ne 2 ]]; then
  echo 'Usage: CAKE_LPR=/path/to/cake_lpr bash replay.sh /path/to/canopy.proof.gz /path/to/replay-work-dir' >&2
  exit 2
fi
: "${CAKE_LPR:?set CAKE_LPR to the compiled CakeML checker}"
export CAKE_LPR
CAKE_LPR=$(realpath "$CAKE_LPR")
proof=$(realpath "$1")
mkdir -p "$2"
work=$(cd "$2" && pwd)
(cd "$here"; sha256sum -c SHA256SUMS)
echo "7284f34994d7228b350354e57eac7042a136e03e8ab7686ca45d6f21cc9659f1  $proof" | sha256sum -c
bash "$here/rebuild.sh" "$work/length-642.cnf"
# Keep these files in a separate work directory; all large shards are resumable.
c++ -O3 -std=c++17 "$here/tools/wave.cc" -o "$work/wave"
c++ -O3 -std=c++17 "$here/tools/rethread.cc" -lzstd -o "$work/rethread"
c++ -O3 -std=c++17 "$here/tools/strict_rup.cc" -o "$work/strict_rup"
export WAVE="$work/wave" RETHREAD="$work/rethread" STRICT="$work/strict_rup"
install -m 755 "$here/tools/verify_lrat.sh" "$work/verify_lrat.sh"
export CERT_CHECK="$work/verify_lrat.sh"
python3 -B "$here/tools/braid.py" build "$work/length-642.cnf" "$proof" "$work/parts" 2 150000 3000 6
python3 -B "$here/tools/braid.py" check "$work/length-642.cnf" "$work/parts"
echo WS5_LENGTH_642_STRICTLY_VERIFIED
