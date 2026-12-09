set -e
cd "$(dirname "$0")"
mkdir -p ../final_runs
node ex_mentor.cjs > ../final_runs/ex_mentor.out
h=""
for i in 1 2 3; do
  node ex_mentor.cjs > /tmp/run_$i.txt
  h="$h $(sha256sum /tmp/run_$i.txt | cut -d' ' -f1)"
done
u=$(echo $h | tr ' ' '\n' | sort -u | grep -c .)
echo "runs=3" > ../final_runs/runs.log
if [ "$u" = "1" ]; then echo "identical=3/3" >> ../final_runs/runs.log; else echo "identical=$u/3" >> ../final_runs/runs.log; fi
echo "node $(node -v)" >> ../final_runs/runs.log
echo "$(git --version)" >> ../final_runs/runs.log
echo FINAL >> ../final_runs/runs.log
cat ../final_runs/ex_mentor.out ../final_runs/runs.log
