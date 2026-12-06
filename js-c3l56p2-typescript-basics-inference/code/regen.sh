#!/bin/sh
set -e
if [ ! -d node_modules ]; then npm install; fi
for e in ex_iface ex_union ex_exhaust ex_disc ex_readonly ex_guard; do
  node "$e.mjs" > "$e.out"
done
rm -rf exp-*
find . -type f ! -name sha256sums.txt ! -path './node_modules/*' | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
