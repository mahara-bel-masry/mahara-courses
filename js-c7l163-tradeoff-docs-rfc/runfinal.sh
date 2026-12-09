set -e
cd "$(dirname "$0")"
mkdir -p ../final_runs
node ex_rfc.cjs > ../final_runs/ex_rfc.out
h=""
for i in 1 2 3; do
  node ex_rfc.cjs > /tmp/r_$i.txt
  h="$h $(sha256sum /tmp/r_$i.txt | cut -d' ' -f1)"
done
u=$(echo $h | tr ' ' '\n' | sort -u | grep -c .)
{ echo "runs=3"; if [ "$u" = "1" ]; then echo "identical=3/3"; else echo "identical=$u/3"; fi; echo "node $(node -v)"; echo "$(git --version)"; echo FINAL; } > ../final_runs/runs.log
cat ../final_runs/ex_rfc.out ../final_runs/runs.log
