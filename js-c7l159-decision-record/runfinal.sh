set -e
cd "$(dirname "$0")"
mkdir -p ../final_runs
node ex_compare.cjs > ../final_runs/ex_compare.out
node ex_cost.cjs > ../final_runs/ex_cost.out
node ex_decision.cjs > ../final_runs/ex_decision.out
rm -rf ../final_runs/tmp && mkdir -p ../final_runs/tmp
for i in 1 2 3; do
  node ex_compare.cjs > ../final_runs/tmp/c$i.txt
  node ex_cost.cjs > ../final_runs/tmp/k$i.txt
  node ex_decision.cjs > ../final_runs/tmp/d$i.txt
done
same=0
for i in 1 2 3; do
  if diff -q ../final_runs/tmp/c$i.txt ../final_runs/tmp/c1.txt >/dev/null && diff -q ../final_runs/tmp/k$i.txt ../final_runs/tmp/k1.txt >/dev/null && diff -q ../final_runs/tmp/d$i.txt ../final_runs/tmp/d1.txt >/dev/null; then
    same=$((same+1))
  fi
done
{
  echo "runs=3"
  echo "identical=$same/3"
  node --version | sed 's/^/node /'
  git --version
  echo FINAL
} > ../final_runs/runs.log
rm -rf ../final_runs/tmp
cat ../final_runs/ex_compare.out ../final_runs/ex_cost.out ../final_runs/ex_decision.out ../final_runs/runs.log
