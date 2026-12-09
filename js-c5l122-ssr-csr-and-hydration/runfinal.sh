set -e
cd /downloads/work/w1221/proj
OUT=/downloads/work/w1221/final_runs
mkdir -p "$OUT"
run(){ name=$1; node "$name.cjs" > "$OUT/$name.out"; node "$name.cjs" > "$OUT/$name.second"; if cmp -s "$OUT/$name.out" "$OUT/$name.second"; then echo "stable $name.out exit=0" >> "$OUT/runs.log"; else echo "unstable $name.out" >> "$OUT/runs.log"; fi; rm -f "$OUT/$name.second"; }
: > "$OUT/runs.log"
run ex_ssr
run ex_csr
run ex_hydrate
run ex_mismatch
run ex_report
node -v >> "$OUT/runs.log"
git --version >> "$OUT/runs.log"
echo FINAL >> "$OUT/runs.log"
