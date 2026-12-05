#!/bin/bash
set -e
for f in exp_table exp_tests exp_choice exp_symbols exp_report; do
  node "$f.cjs" > "$f.out"
done
sha256sum data.cjs check.cjs report.cjs words.cjs exp_table.cjs exp_tests.cjs exp_choice.cjs exp_symbols.cjs exp_report.cjs exp_table.out exp_tests.out exp_choice.out exp_symbols.out exp_report.out regen.sh runs.log file_list.txt > sha256sums.txt
echo SHAOK
