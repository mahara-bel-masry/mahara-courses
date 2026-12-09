#!/bin/bash
set -u
cd "$(dirname "$0")"
mkdir -p ../final_runs
LOG=../final_runs/runs.log
TMP=$(mktemp -d)
{
for e in ex_weak ex_registry ex_limit ex_report; do
  node --expose-gc "$e.cjs" > "../final_runs/$e.out" 2>&1; rc=$?
  node --expose-gc "$e.cjs" > "$TMP/$e.out" 2>&1
  if diff -q "../final_runs/$e.out" "$TMP/$e.out" > /dev/null; then echo "stable $e.out exit=$rc"; else echo "DIFF $e.out exit=$rc"; fi
done
node -v
git --version
echo FINAL
} > "$LOG" 2>&1
rm -rf "$TMP"
cat "$LOG"
