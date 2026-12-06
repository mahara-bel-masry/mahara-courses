#!/bin/sh
set -e
for f in exp_all exp_all_fail exp_allsettled exp_race exp_any; do
  node "$f.cjs" > "$f.out"
done
# Promise.try is native in Node 24+; on older Node we load the shim so the output is identical.
node -r ./node22-promise-try.cjs exp_try.cjs > exp_try.out
ls -1 *.cjs *.out regen.sh | sort > file_list.txt
sha256sum *.cjs *.out file_list.txt regen.sh README.md > sha256sums.txt
