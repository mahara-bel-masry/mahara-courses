#!/bin/sh
set -e
cd "$(dirname "$0")"
for f in exp_*.cjs; do
  node "$f" > "${f%.cjs}.out"
done
echo REGENOK
