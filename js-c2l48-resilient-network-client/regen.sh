#!/bin/sh
set -e
cd "$(dirname "$0")"
for f in exp_retry exp_budget exp_cancel exp_cache exp_limit exp_dedupe exp_exhaust exp_order; do
  /usr/bin/node "$f.mjs" > "$f.out"
done
ls | grep -v sha256sums | sort | xargs sha256sum > sha256sums.txt
echo REGENOK
