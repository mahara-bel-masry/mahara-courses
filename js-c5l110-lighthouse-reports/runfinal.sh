#!/bin/bash
set -u
cd "$(dirname "$0")"
mkdir -p ../final_runs
TMP=$(mktemp -d)
for e in ex_audits ex_opportunities ex_priorities ex_compare ex_report; do
  node "$e.cjs" > "../final_runs/$e.out" 2>&1; rc=$?
  node "$e.cjs" > "$TMP/$e.out" 2>&1
  if diff -q "../final_runs/$e.out" "$TMP/$e.out" > /dev/null; then echo "stable $e.out exit=$rc"; else echo "DIFF $e.out exit=$rc"; fi
done
rm -rf "$TMP"
node -v
git --version
echo FINAL
