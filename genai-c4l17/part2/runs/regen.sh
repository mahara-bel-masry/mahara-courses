#!/bin/bash
# regen.sh - regenerates the replies, the fixed module, the report, every .out, runs.log and sha256sums.txt from scratch.
set -e
cd "$(dirname "$0")"
echo "regen $(date -u +%Y-%m-%dT%H:%M:%SZ)" > runs.log
echo "node $(node -v)" >> runs.log
node -p "'platform ' + process.platform + ' ' + process.arch" >> runs.log
echo "tz ${TZ:-unset}" >> runs.log
for b in sess_receive sess_fix sess_rereview sess_report exp_defensive exp_silent exp_broaden; do
  node "$b.cjs" > "$b.out" 2>&1
  out2=$(node "$b.cjs" 2>&1)
  if [ "$out2" == "$(cat "$b.out")" ]; then echo "$b same" >> runs.log; else echo "$b DIFF" >> runs.log; fi
done
find . -type f ! -name sha256sums.txt -print0 | sort -z | xargs -0 sha256sum > sha256sums.txt
