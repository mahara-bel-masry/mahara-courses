set -e
cd /downloads/work/w1151/proj
OUT=/downloads/work/w1151/final_runs
mkdir -p "$OUT"
: > "$OUT/runs.log"
for e in ex_before ex_after ex_css ex_report; do
  node $e.cjs > /tmp/c1.txt
  node $e.cjs > /tmp/c2.txt
  n=$(wc -l < /tmp/c1.txt)
  if diff -q /tmp/c1.txt /tmp/c2.txt >/dev/null; then
    cp /tmp/c1.txt "$OUT/$e.out"
    echo "stable $n of $n $e.out" >> "$OUT/runs.log"
  else
    echo "differs $e.out" >> "$OUT/runs.log"
  fi
done
echo "node $(node -v)" >> "$OUT/runs.log"
echo "git $(git --version | cut -d' ' -f3)" >> "$OUT/runs.log"
