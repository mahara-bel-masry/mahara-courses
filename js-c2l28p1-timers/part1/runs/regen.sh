#!/bin/sh
set -e
for f in exp_order exp_chain exp_interval exp_block exp_load exp_clamp; do
  node "$f.cjs" > "$f.out"
done
ls -1 *.cjs *.out regen.sh | sort > file_list.txt
sha256sum *.cjs *.out file_list.txt regen.sh > sha256sums.txt
