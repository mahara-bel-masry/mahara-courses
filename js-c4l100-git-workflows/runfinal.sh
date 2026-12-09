set -e
cd "$(dirname "$0")"
OUT=../final_runs
mkdir -p "$OUT"
: > "$OUT/runs.log"
for e in ex_branches.sh ex_ff.sh ex_merge.sh ex_rebase.sh ex_conflict.sh ex_cherry.sh ex_stash.sh ex_report.sh; do
  bash $e > /tmp/c1.txt
  bash $e > /tmp/c2.txt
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
