set -e
cd "$(dirname "$0")"
OUT=../final_runs
mkdir -p "$OUT"
: > "$OUT/runs.log"
for e in ex_plan.cjs ex_run_ok.cjs ex_skip.cjs ex_fail.cjs ex_matrix.cjs ex_cache.cjs ex_artifacts.cjs ex_report.cjs; do
  node $e > /tmp/c1.txt
  node $e > /tmp/c2.txt
  n=$(wc -l < /tmp/c1.txt)
  if diff -q /tmp/c1.txt /tmp/c2.txt >/dev/null; then
    cp /tmp/c1.txt "$OUT/${e%.*}.out"
    echo "stable $n of $n ${e%.*}.out" >> "$OUT/runs.log"
  else
    echo "differs ${e%.*}.out" >> "$OUT/runs.log"
  fi
done
echo "node $(node -v)" >> "$OUT/runs.log"
echo "git $(git --version | cut -d' ' -f3)" >> "$OUT/runs.log"
