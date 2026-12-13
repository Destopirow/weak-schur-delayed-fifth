#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")";pwd)"
target="${1:-$here}"
mkdir -p "$target"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
rev=b36759c4ca6e99cdbac8cd8d28530f64925395fb
base="https://codeload.github.com/Destopirow/weak-schur-delayed-fifth/tar.gz/$rev"
curl -fsSL --retry 2 --max-time 300 "$base"|tar -xz -C "$tmp" --strip-components=1
(cd "$tmp";sha256sum -c SHA256SUMS;LC_ALL=C cat parts/part-* >prefix-equality-tapes.tar;sha256sum -c "$here/CONCAT-SHA256SUMS")
mkdir -p "$target/proofs"
tar -xf "$tmp/prefix-equality-tapes.tar" -C "$target/proofs"
(cd "$target/proofs";cmp PROOFS-SHA256SUMS "$here/PROOFS-SHA256SUMS";sha256sum -c "$here/PROOFS-SHA256SUMS")
