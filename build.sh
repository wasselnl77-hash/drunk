#!/bin/sh
# Builds both programs. Needs Coal: https://github.com/wasselnl77-hash/coal
# --any makes them run on every 64-bit PC, not only on this one.
set -e
cd "$(dirname "$0")"
coal test launch.coal
coal build main.coal -o drunk --any
coal build terminal.coal -o drunk-terminal --any
