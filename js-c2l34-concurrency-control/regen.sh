#!/bin/sh
set -e
for f in exp_seq exp_parallel exp_pool exp_max exp_batches exp_queue; do
  node "$f.cjs" > "$f.out"
done
ls -1 *.cjs *.out regen.sh | sort > file_list.txt
sha256sum *.cjs *.out file_list.txt regen.sh > sha256sums.txt
