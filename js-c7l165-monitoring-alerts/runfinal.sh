set -e
cd "$(dirname "$0")"
mkdir -p ../final_runs
node ex_mon.cjs > ../final_runs/ex_mon.out
node ex_mon.cjs >> ../final_runs/ex_mon.out
node ex_mon.cjs >> ../final_runs/ex_mon.out
{ node --version; git --version; echo FINAL; } >> ../final_runs/runs.log
cat ../final_runs/ex_mon.out
cat ../final_runs/runs.log
