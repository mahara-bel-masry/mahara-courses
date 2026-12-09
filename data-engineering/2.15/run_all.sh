#!/usr/bin/env bash
# بيشغّل خطوات اللاب كلها بالترتيب (p01 .. p21) ويطبع كود خروج كل خطوة.
set -u
PY="${1:-python3}"
cd "$(dirname "$0")"
OUT=$(mktemp -d)
fail=0
for f in p*.py; do
  name=$(basename "$f" .py)
  "$PY" "$f" > "$OUT/$name.out" 2>&1
  rc=$?
  echo "== $name exit $rc"
  [ $rc -ne 0 ] && fail=$((fail+1))
done
echo "failed steps: $fail"
echo "outputs: $OUT"
