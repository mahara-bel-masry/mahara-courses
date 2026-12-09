#!/bin/bash
D="$(dirname "$0")"
n=0; lines=0; zero=true
for f in ex_branches.sh ex_ff.sh ex_merge.sh ex_rebase.sh ex_conflict.sh ex_cherry.sh ex_stash.sh; do
  out=$(bash "$D/$f"); rc=$?
  n=$((n+1)); lines=$((lines+$(printf '%s\n' "$out" | wc -l | tr -d ' ')))
  [ "$rc" = "0" ] || zero=false
  printf '%s\n' "$out"
done
echo "report_exps=$n"
echo "report_lines=$lines"
echo "report_all_exit_zero=$zero"
