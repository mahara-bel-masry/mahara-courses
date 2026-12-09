set -e
cd /downloads/work/w1131/proj
OUT=/downloads/work/w1131/final_runs
mkdir -p "$OUT"
: > "$OUT/runs.log"
for e in ex_before ex_after ex_delta ex_report; do
  node $e.cjs > /tmp/b1.txt
  node $e.cjs > /tmp/b2.txt
  n=$(wc -l < /tmp/b1.txt)
  if diff -q /tmp/b1.txt /tmp/b2.txt >/dev/null; then
    cp /tmp/b1.txt "$OUT/$e.out"
    echo "stable $n of $n $e.out" >> "$OUT/runs.log"
  else
    echo "differs $e.out" >> "$OUT/runs.log"
  fi
done
echo "node $(node -v)" >> "$OUT/runs.log"
echo "git $(git --version | cut -d' ' -f3)" >> "$OUT/runs.log"
