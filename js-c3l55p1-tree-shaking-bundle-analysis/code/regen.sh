#!/bin/sh
set -e
if [ ! -d node_modules ]; then npm install; fi
for e in ex_unused ex_barrel ex_side ex_pure ex_dead ex_dynamic; do
  node "$e.mjs" > "$e.out"
done
rm -rf dist dist-*
find . -type f ! -name sha256sums.txt ! -path './node_modules/*' | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
