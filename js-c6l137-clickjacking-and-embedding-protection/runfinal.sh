#!/bin/sh
set -e
cd "$(dirname "$0")"
mkdir -p ../final_runs
: > ../final_runs/runs.log
for e in ex_check ex_headers ex_sandbox ex_decision ex_report; do
  node $e.cjs > ../final_runs/$e.out 2>&1
  node $e.cjs > /tmp/$e.2 2>&1
  diff -q ../final_runs/$e.out /tmp/$e.2 > /dev/null
  echo "stable $e.out exit=0" >> ../final_runs/runs.log
done
node -v >> ../final_runs/runs.log
git --version >> ../final_runs/runs.log
echo FINAL >> ../final_runs/runs.log
