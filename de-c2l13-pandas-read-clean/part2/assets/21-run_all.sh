#!/usr/bin/env bash
set -u
PY="${1:-python3.10}"
cd "$(dirname "$0")/.."
fail=0
for f in assets/p*.py; do
  name=$(basename "$f" .py)
  echo "== $name"
  PYTHONPATH=assets "$PY" "$f" > "run/$name.out" 2>&1
  rc=$?
  echo "   exit $rc"
  [ $rc -ne 0 ] && fail=$((fail+1))
done
echo "failed steps: $fail"
