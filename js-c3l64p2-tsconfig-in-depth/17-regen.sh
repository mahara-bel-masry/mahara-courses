#!/bin/sh
set -e
export TZ=Africa/Cairo
: > runs.log
echo "regen $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> runs.log
echo "node $(node -v)" >> runs.log
echo "typescript $(node node_modules/typescript/bin/tsc -v)" >> runs.log
echo "platform $(uname -s) $(uname -m)" >> runs.log
echo "tz $TZ" >> runs.log
for e in ex_index ex_propinit ex_catchvar ex_implicitret ex_bindcall ex_override; do
  node "$e.mjs" > "$e.out"
  node "$e.mjs" > /tmp/rerun64b.txt
  if cmp -s "$e.out" /tmp/rerun64b.txt; then echo "$e same" >> runs.log; else echo "$e DIFF" >> runs.log; fi
done
rm -rf tmp-*
find . -type f ! -name sha256sums.txt ! -path './node_modules/*' | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
