#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
home=$PWD
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
commit=2b6d3680181b6bb4c108687abe6e47b3e52ad409
curl -fsSL --retry 2 "https://codeload.github.com/Destopirow/weak-schur-delayed-fifth/tar.gz/$commit" | tar -xz -C "$tmp" --strip-components=1
(
  cd "$tmp"
  sha256sum --status -c SHA256SUMS
  LC_ALL=C cat parts/part-* >odd-erasure-proofs.tar.xz
  sha256sum -c ARCHIVE-SHA256SUMS
  mkdir decoded
  tar -xJf odd-erasure-proofs.tar.xz -C decoded
  cd decoded
  sha256sum --status -c "$home/PROOFS-SHA256SUMS"
)
mkdir -p proof two-proof
cp -n "$tmp/decoded/proof/"*.rup proof/
cp -n "$tmp/decoded/two-proof/"*.rup two-proof/
sha256sum --status -c PROOFS-SHA256SUMS
echo "HOSTED_PROOF_ARCHIVE_VERIFIED"

