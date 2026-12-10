#!/bin/bash
set -e
cd "$(dirname "$0")"
mkdir -p ../final_runs
node ex_ws.cjs > ../final_runs/ex_ws.out
node ex_sse.cjs > ../final_runs/ex_sse.out
node ex_compare.cjs > ../final_runs/ex_compare.out
node ex_ws.cjs > /tmp/w2.txt
diff -q ../final_runs/ex_ws.out /tmp/w2.txt >/dev/null && echo 'identical=2/2' > ../final_runs/runs.log
node -v >> ../final_runs/runs.log
git --version >> ../final_runs/runs.log
echo FINAL >> ../final_runs/runs.log
