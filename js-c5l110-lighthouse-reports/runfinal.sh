set -e
cd /downloads/work/w1101/proj
rm -rf ../final_runs && mkdir -p ../final_runs
TMP=$(mktemp -d)
for e in ex_audits ex_opportunities ex_priorities ex_compare ex_report; do
  for r in 1 2; do node $e.cjs > $TMP/$e.$r.out; done
  cp $TMP/$e.1.out ../final_runs/$e.out
  if diff -q $TMP/$e.1.out $TMP/$e.2.out >/dev/null; then
    echo "stable $(wc -l < $TMP/$e.1.out) of $(wc -l < $TMP/$e.1.out) $e.out" >> ../final_runs/runs.log
  else
    echo "differs $e" >> ../final_runs/runs.log
  fi
  echo "differs $(diff $TMP/$e.1.out $TMP/$e.2.out | wc -l) $e.out" >> ../final_runs/runs.log
done
echo "node $(node -v)" >> ../final_runs/runs.log
echo "git $(git --version | awk '{print $3}')" >> ../final_runs/runs.log
rm -rf $TMP
