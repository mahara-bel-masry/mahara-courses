#!/bin/sh
set -e
cd "$(dirname "$0")"
for f in exp_*.cjs; do
  node "$f" > "${f%.cjs}.out"
done
echo REGENOK
sha256sum exp_*.cjs exp_*.out regen.sh lab-and-runs.md > sha256sums.txt
