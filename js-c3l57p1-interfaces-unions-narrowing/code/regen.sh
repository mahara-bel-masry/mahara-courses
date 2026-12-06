#!/bin/sh
set -e
if [ ! -d node_modules ]; then npm install; fi
for e in ex_optional ex_index ex_inop ex_assert ex_excess ex_neverfn; do
  node "$e.mjs" > "$e.out"
done
rm -rf exp-*
find . -type f ! -name sha256sums.txt ! -path './node_modules/*' | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
