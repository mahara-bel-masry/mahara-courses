#!/usr/bin/env bash
# Runs every step in order; each step writes its own log to run/<step>.out
set -u
PY=${1:-python3}
cd "$(dirname "$0")/.." || exit 1
rm -f run/*.out
rm -f data/store.db data/store.duckdb
steps=$(ls assets/p*.py | sort)
ok=0
bad=0
for f in $steps; do
  name=$(basename "$f" .py)
  if "$PY" "$f" > "run/$name.out" 2>&1; then
    ok=$((ok+1))
  else
    bad=$((bad+1))
    echo "FAILED $name"
  fi
done
echo "steps: $((ok+bad)) · failed steps: $bad"
