set -e
cd "$(dirname "$0")"
mkdir -p ../final_runs
node ex_legacy.cjs > ../final_runs/ex_legacy.out
node ex_safe.cjs > ../final_runs/ex_safe.out
node ex_suite.cjs > ../final_runs/ex_suite.out
for i in 1 2 3; do
  node ex_legacy.cjs; node ex_safe.cjs; node ex_suite.cjs
done > /tmp/run_three.txt
n=$(sort /tmp/run_three.txt | md5sum | cut -c1-8)
u=$(awk 'NR<=15' /tmp/run_three.txt | md5sum | cut -c1-8)
{
  echo "runs=3"
  if [ "$(awk 'NR<=15' /tmp/run_three.txt | md5sum | cut -c1-8)" = "$(awk 'NR>15&&NR<=30' /tmp/run_three.txt | md5sum | cut -c1-8)" ] && [ "$(awk 'NR>15&&NR<=30' /tmp/run_three.txt | md5sum | cut -c1-8)" = "$(awk 'NR>30' /tmp/run_three.txt | md5sum | cut -c1-8)" ]; then echo "identical=3/3"; else echo "identical=0/3"; fi
  echo "node $(node -v)"
  echo "git $(git --version | sed 's/^git //')"
  echo FINAL
} > ../final_runs/runs.log
cat ../final_runs/runs.log
