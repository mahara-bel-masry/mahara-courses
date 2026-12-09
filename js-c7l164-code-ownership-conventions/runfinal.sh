set -e
cd "$(dirname "$0")"
mkdir -p ../final_runs
node ex_scale.cjs > ../final_runs/ex_scale.out
h=""
for i in 1 2 3; do
  node ex_scale.cjs > /tmp/s_$i.txt
  h="$h $(sha256sum /tmp/s_$i.txt | cut -d' ' -f1)"
done
u=$(echo $h | tr ' ' '\n' | sort -u | grep -c .)
{ echo "runs=3"; if [ "$u" = "1" ]; then echo "identical=3/3"; else echo "identical=$u/3"; fi; echo "node $(node -v)"; echo "$(git --version)"; echo FINAL; } > ../final_runs/runs.log
cat ../final_runs/ex_scale.out ../final_runs/runs.log
