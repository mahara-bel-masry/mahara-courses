set -e
cd /downloads/work/w1091/proj
rm -rf ../final_runs && mkdir -p ../final_runs
for e in ex_lcp ex_cls ex_inp ex_vitals ex_report; do
  for r in 1 2; do node $e.cjs > /tmp/$e.$r.out; done
  cp /tmp/$e.1.out ../final_runs/$e.out
  if diff -q /tmp/$e.1.out /tmp/$e.2.out >/dev/null; then
    echo "stable $(wc -l < /tmp/$e.1.out) of $(wc -l < /tmp/$e.1.out) $e.out" >> ../final_runs/runs.log
  else
    echo "differs $e" >> ../final_runs/runs.log
  fi
  echo "differs $(diff /tmp/$e.1.out /tmp/$e.2.out | wc -l) $e.out" >> /tmp/df.$e
done
cat /tmp/df.* >> ../final_runs/runs.log
echo "node $(node -v)" >> ../final_runs/runs.log
echo "git $(git --version | awk '{print $3}')" >> ../final_runs/runs.log
