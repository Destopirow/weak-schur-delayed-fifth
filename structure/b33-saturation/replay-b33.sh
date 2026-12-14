#!/usr/bin/env bash
# Exact checks on a clean extraction; no solver or discovery logs required.
set -eu
cd "$(dirname "$0")"
: "${DRAT:=drat-trim}"
export DRAT
sha256sum -c front33.sha256
python3 -B census_check.py
python3 -B obstruction_check.py
g++ -O3 -march=native -std=c++17 -DPORTABLE -fno-strict-aliasing orbit4.cc -o orbit4
ORBIT_EXE=./orbit4 python3 -B replay33.py
