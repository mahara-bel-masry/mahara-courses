#!/bin/sh
set -e
cd "$(dirname "$0")"
for f in exp_*.cjs; do
  node "$f" > "${f%.cjs}.out"
done
sha256sum exp_*.cjs exp_*.out regen.sh > sha256sums.txt
echo REGENOK
