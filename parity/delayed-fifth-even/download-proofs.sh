#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
home=$PWD
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
commit=3076d427ae570cead21711c5d542dd4cdd59c743
curl -fsSL --retry 2 "https://codeload.github.com/Destopirow/weak-schur-delayed-fifth/tar.gz/$commit" | tar -xz -C "$tmp" --strip-components=1
(
  cd "$tmp"
  sha256sum --status -c SHA256SUMS
  LC_ALL=C cat parts/part-* >even-prefix-proofs.tar
  sha256sum -c ARCHIVE-SHA256SUMS
  mkdir decoded
  tar -xf even-prefix-proofs.tar -C decoded
  cd decoded
  sha256sum --status -c "$home/PROOFS-SHA256SUMS"
)
mkdir -p out
cp -n "$tmp/decoded/out/"*.core.gz out/
sha256sum --status -c PROOFS-SHA256SUMS
echo "HOSTED_EVEN_ARCHIVE_VERIFIED"

