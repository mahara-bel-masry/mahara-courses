#!/bin/sh
set -e
for f in exp_chain exp_await exp_same_order exp_timer exp_throw exp_return; do
  node "$f.cjs" > "$f.out"
done
ls -1 *.cjs *.out regen.sh | sort > file_list.txt
sha256sum *.cjs *.out file_list.txt regen.sh > sha256sums.txt
