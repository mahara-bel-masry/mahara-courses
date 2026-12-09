set -e
cd /downloads/work/w1121/proj
OUT=/downloads/work/w1121/final_runs
mkdir -p "$OUT"
: > "$OUT/runs.log"
for e in ex_phases ex_modules ex_functions ex_report; do
  node $e.cjs > /tmp/a1.txt
  node $e.cjs > /tmp/a2.txt
  n=$(wc -l < /tmp/a1.txt)
  if diff -q /tmp/a1.txt /tmp/a2.txt >/dev/null; then
    cp /tmp/a1.txt "$OUT/$e.out"
    echo "stable $n of $n $e.out" >> "$OUT/runs.log"
  else
    echo "differs $e.out" >> "$OUT/runs.log"
  fi
done
echo "node $(node -v)" >> "$OUT/runs.log"
echo "git $(git --version | cut -d' ' -f3)" >> "$OUT/runs.log"
