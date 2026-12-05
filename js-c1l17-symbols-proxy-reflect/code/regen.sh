#!/bin/bash
set -e
for f in exp_table exp_tests exp_choice exp_symbols exp_report exp_cause exp_guard exp_paper; do
  node "$f.cjs" > "$f.out"
done
node exp_pack.cjs > exp_pack.out
sha256sum data.cjs check.cjs report.cjs words.cjs cause.cjs paper.cjs exp_table.cjs exp_tests.cjs exp_choice.cjs exp_symbols.cjs exp_report.cjs exp_cause.cjs exp_guard.cjs exp_paper.cjs exp_pack.cjs exp_table.out exp_tests.out exp_choice.out exp_symbols.out exp_report.out exp_cause.out exp_guard.out exp_paper.out exp_pack.out regen.sh runs.log file_list.txt > sha256sums.txt
echo SHAOK
