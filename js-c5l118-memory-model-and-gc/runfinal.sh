set -e
cd "$(dirname "$0")"
OUT=../final_runs
mkdir -p "$OUT"
: > "$OUT/runs.log"
for f in ex_heap ex_cycle ex_cache ex_report; do
  node $f.cjs > "$OUT/$f.a"
  node $f.cjs > "$OUT/$f.b"
  if cmp -s "$OUT/$f.a" "$OUT/$f.b"; then
    n=$(wc -l < "$OUT/$f.a")
    echo "stable $n of $n $f.out" >> "$OUT/runs.log"
    cp "$OUT/$f.a" "$OUT/$f.out"
  else
    echo "differs $f" >> "$OUT/runs.log"
  fi
  rm -f "$OUT/$f.a" "$OUT/$f.b"
done
echo "node $(node -v)" >> "$OUT/runs.log"
echo "git $(git --version | awk '{print $3}')" >> "$OUT/runs.log"
