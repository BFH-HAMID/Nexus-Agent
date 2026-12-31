#!/bin/sh
# Build the optional native defensive binaries into native/bin/.
#   nexus-guard     Nim   (needs nim >= 2.0; optional — the Python reference is used otherwise)
#   nexus-sentinel  Rust  (needs cargo;      optional — `nexus sentinel` reports how to build it)
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
repo="$(dirname "$here")"
mkdir -p "$here/bin"

if command -v nim >/dev/null 2>&1; then
  nim c -d:release --opt:speed --skipUserCfg --skipParentCfg --hints:off \
    --nimcache:"$repo/.cache/nim-guard" -o:"$here/bin/nexus-guard" "$here/nim/nexus_guard.nim"
  echo "built $here/bin/nexus-guard"
else
  echo "skip nexus-guard: nim not found (python reference will be used)"
fi

if command -v cargo >/dev/null 2>&1; then
  cargo build --release --manifest-path "$here/rust/nexus-sentinel/Cargo.toml"
  cp "$here/rust/nexus-sentinel/target/release/nexus-sentinel" "$here/bin/nexus-sentinel"
  echo "built $here/bin/nexus-sentinel"
else
  echo "skip nexus-sentinel: cargo not found"
fi
