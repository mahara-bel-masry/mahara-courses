#!/bin/sh
set -e
for f in exp_abort_err exp_listener exp_many exp_race exp_signal exp_timeout; do
  node "$f.cjs" > "$f.out"
done
ls -1 *.cjs *.out regen.sh | sort > file_list.txt
sha256sum *.cjs *.out file_list.txt regen.sh > sha256sums.txt
