set -e
cd "$(dirname "$0")"
mkdir -p ../final_runs
node ex_steps.cjs > ../final_runs/ex_steps.out
node ex_series.cjs > ../final_runs/ex_series.out
node ex_guard.cjs > ../final_runs/ex_guard.out
for i in 1 2 3; do node ex_steps.cjs; node ex_series.cjs; node ex_guard.cjs; done > /tmp/r3_158.txt
n=$(wc -l < /tmp/r3_158.txt)
h1=$(awk -v n="$((n/3))" 'NR<=n' /tmp/r3_158.txt | md5sum | cut -c1-8)
h2=$(awk -v n="$((n/3))" 'NR>n&&NR<=2*n' /tmp/r3_158.txt | md5sum | cut -c1-8)
h3=$(awk -v n="$((n/3))" 'NR>2*n' /tmp/r3_158.txt | md5sum | cut -c1-8)
{
  echo "runs=3"
  if [ "$h1" = "$h2" ] && [ "$h2" = "$h3" ]; then echo "identical=3/3"; else echo "identical=0/3"; fi
  echo "node $(node -v)"
  echo "git $(git --version | sed 's/^git //')"
  echo FINAL
} > ../final_runs/runs.log
cat ../final_runs/runs.log
