set -e
cd "$(dirname "$0")"
mkdir -p ../final_runs
node ex_ai.cjs > ../final_runs/ex_ai.out
rm -rf ../final_runs/tmp && mkdir -p ../final_runs/tmp
for i in 1 2 3; do node ex_ai.cjs > ../final_runs/tmp/a$i.txt; done
same=0
for i in 1 2 3; do if diff -q ../final_runs/tmp/a$i.txt ../final_runs/tmp/a1.txt >/dev/null; then same=$((same+1)); fi; done
{
  echo "runs=3"
  echo "identical=$same/3"
  node --version | sed 's/^/node /'
  git --version
  echo FINAL
} > ../final_runs/runs.log
rm -rf ../final_runs/tmp
cat ../final_runs/ex_ai.out ../final_runs/runs.log
