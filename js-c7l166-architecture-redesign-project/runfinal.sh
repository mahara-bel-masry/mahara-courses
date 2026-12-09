set -e
cd "$(dirname "$0")"
mkdir -p ../final_runs
node ex_arch.cjs > ../final_runs/ex_arch.out
node ex_arch.cjs >> ../final_runs/ex_arch.out
node ex_arch.cjs >> ../final_runs/ex_arch.out
{ node --version; git --version; echo FINAL; } >> ../final_runs/runs.log
cat ../final_runs/ex_arch.out
cat ../final_runs/runs.log
