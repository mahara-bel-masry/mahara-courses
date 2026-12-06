#!/bin/sh
set -e
if [ ! -d node_modules ]; then npm install; fi
for e in ex_raw ex_manifest ex_chunks ex_minify ex_dep ex_compare; do
  node "$e.mjs" > "$e.out"
done
rm -rf dist dist-*
find . -type f ! -name sha256sums.txt ! -path './node_modules/*' | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
