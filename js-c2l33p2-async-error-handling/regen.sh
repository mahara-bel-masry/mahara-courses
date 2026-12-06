#!/bin/sh
set -e
for f in exp_catch exp_chain_catch exp_unhandled exp_aggregate exp_finally exp_rethrow; do
  node "$f.cjs" > "$f.out"
done
ls -1 *.cjs *.out regen.sh | sort > file_list.txt
sha256sum *.cjs *.out file_list.txt regen.sh lab-and-runs.md > sha256sums.txt
