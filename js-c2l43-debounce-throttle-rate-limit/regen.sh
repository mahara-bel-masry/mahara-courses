#!/bin/sh
set -e
for f in exp_*.cjs; do
  node "$f" > "${f%.cjs}.out"
done
sha256sum exp_*.cjs exp_*.out regen.sh lab-and-runs.md > sha256sums.txt
