#!/bin/bash
set -u
cd "$(dirname "$0")"
mkdir -p ../final_runs
LOG=../final_runs/runs.log
TMP=$(mktemp -d)
{
for e in ex_main ex_worker ex_transfer ex_pool ex_report; do
  node "$e.cjs" > "../final_runs/$e.out" 2>&1; rc=$?
  node "$e.cjs" > "$TMP/$e.out" 2>&1
  if diff -q "../final_runs/$e.out" "$TMP/$e.out" > /dev/null; then echo "stable $e.out exit=$rc"; else echo "DIFF $e.out exit=$rc"; fi
done
node -v
git --version
echo FINAL
} > "$LOG" 2>&1
rm -rf "$TMP"
cat "$LOG"
