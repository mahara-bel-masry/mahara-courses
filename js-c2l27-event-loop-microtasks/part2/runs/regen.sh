#!/bin/sh
set -e
for f in exp_order exp_nexttick exp_await exp_timers exp_starvation exp_report; do
  node "$f.cjs" > "$f.out"
done
ls -1 *.cjs *.out regen.sh | sort > file_list.txt
sha256sum *.cjs *.out file_list.txt regen.sh > sha256sums.txt
