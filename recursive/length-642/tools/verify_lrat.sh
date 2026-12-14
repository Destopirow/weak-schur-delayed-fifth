#!/usr/bin/env bash
set -euo pipefail
: "${STRICT:?set STRICT to the compiled strict_rup executable}"
: "${CAKE_LPR:?set CAKE_LPR to the compiled cake_lpr executable}"
heap="${CAKE_HEAP:-3072}"
stack="${CAKE_STACK:-128}"
answer=$("$STRICT" "$1" --pass | "$CAKE_LPR" "--CML_HEAP_SIZE=$heap" "--CML_STACK_SIZE=$stack" "$1" /dev/stdin)
printf '%s\n' "$answer"
test "$answer" = 's VERIFIED UNSAT'
