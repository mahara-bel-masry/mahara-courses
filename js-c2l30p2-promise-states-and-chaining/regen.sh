#!/bin/sh
set -e
for f in exp_states exp_then_order exp_chain exp_error exp_missing_return exp_finally exp_finally_override; do
  node "$f.cjs" > "$f.out"
done
ls -1 *.cjs *.out regen.sh | sort > file_list.txt
sha256sum *.cjs *.out file_list.txt regen.sh > sha256sums.txt
