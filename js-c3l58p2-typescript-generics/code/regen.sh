#!/bin/sh
set -e
if [ ! -d node_modules ]; then npm install; fi
for e in ex_default ex_pair ex_iface ex_clsm ex_async ex_bound; do
  node "$e.mjs" > "$e.out"
done
rm -rf exp-*
find . -type f ! -name sha256sums.txt ! -path './node_modules/*' | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
