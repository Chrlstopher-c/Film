#!/bin/sh
# Compile la cuisson vers un binaire hors du depot. Sortie : $CUISSON_BIN ou 1er argument.
set -eu
ICI=$(cd "$(dirname "$0")" && pwd)
BIN=${1:-${CUISSON_BIN:-/tmp/claude-0/s/438679989165/scratchpad/bin/cuisson}}
mkdir -p "$(dirname "$BIN")"
gcc -std=c11 -O3 -march=x86-64-v3 -fopenmp -Wall -Wextra -o "$BIN" "$ICI/cuisson.c" -lm
echo "$BIN"
