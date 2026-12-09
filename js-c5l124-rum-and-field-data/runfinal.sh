set -e
cd "$(dirname "$0")"
OUT=../final_runs
mkdir -p "$OUT"
LOG="$OUT/runs.log"
: > "$LOG"
for f in ex_beacons ex_percentiles ex_sessions ex_consent ex_report; do
  node "$f.cjs" > "$OUT/$f.1"
  node "$f.cjs" > "$OUT/$f.2"
  if cmp -s "$OUT/$f.1" "$OUT/$f.2"; then
    mv "$OUT/$f.1" "$OUT/$f.out"
    rm -f "$OUT/$f.2"
    echo "stable $f.out exit=0" >> "$LOG"
  else
    echo "unstable $f.cjs" >> "$LOG"
  fi
done
node --version >> "$LOG"
git --version >> "$LOG"
echo FINAL >> "$LOG"
