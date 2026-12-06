#!/bin/sh
set -e
if [ ! -d node_modules ]; then npm install; fi
for e in ex_infer ex_any ex_strict ex_js ex_emit ex_convert; do
  node "$e.mjs" > "$e.out"
done
rm -rf exp-*
find . -type f ! -name sha256sums.txt ! -path './node_modules/*' | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
