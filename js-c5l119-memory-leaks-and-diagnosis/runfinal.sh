#!/bin/bash
set -e
cd "$(dirname "$0")"
mkdir -p ../final_runs
for f in ex_leak ex_fix ex_snapshot ex_report; do
  node "$f.cjs" > "../final_runs/$f.out"
  node "$f.cjs" > "/tmp/$f.second"
  diff -q "../final_runs/$f.out" "/tmp/$f.second" >> ../final_runs/runs.log
  echo "stable $(wc -l < "../final_runs/$f.out") of $(wc -l < "../final_runs/$f.out") $f.out" >> ../final_runs/runs.log
done
node -v >> ../final_runs/runs.log
git --version >> ../final_runs/runs.log
echo FINAL > ../final_runs/FINAL_MARK
