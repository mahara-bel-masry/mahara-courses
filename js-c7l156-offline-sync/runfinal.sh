set -e
cd "$(dirname "$0")"
mkdir -p ../final_runs
node ex_offline.cjs > ../final_runs/ex_offline.out
node ex_queue.cjs > ../final_runs/ex_queue.out
node ex_compare.cjs > ../final_runs/ex_compare.out
a=$(cat ../final_runs/ex_offline.out ../final_runs/ex_queue.out ../final_runs/ex_compare.out | sha256sum | cut -c1-16)
for i in 1 2 3; do
  node ex_offline.cjs > /tmp/r$i-a.txt
  node ex_queue.cjs > /tmp/r$i-b.txt
  node ex_compare.cjs > /tmp/r$i-c.txt
done
ok=0
for i in 1 2 3; do
  if cmp -s /tmp/r$i-a.txt ../final_runs/ex_offline.out && cmp -s /tmp/r$i-b.txt ../final_runs/ex_queue.out && cmp -s /tmp/r$i-c.txt ../final_runs/ex_compare.out; then ok=$((ok+1)); fi
done
echo "identical=$ok/3" > ../final_runs/runs.log
node -v >> ../final_runs/runs.log
git --version >> ../final_runs/runs.log
echo FINAL >> ../final_runs/runs.log
cat ../final_runs/ex_offline.out ../final_runs/ex_queue.out ../final_runs/ex_compare.out
cat ../final_runs/runs.log
