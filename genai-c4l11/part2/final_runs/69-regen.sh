#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
body=$(mktemp)
for s in ex_legacy ex_service ex_seam ex_narrow ex_report; do
  node "$s.cjs" > "$s.out"
  node "$s.cjs" > "$s.out.again"
  if cmp -s "$s.out" "$s.out.again"; then
    echo "same  $s.out" >> "$body"
  else
    echo "DIFF  $s.out" >> "$body"
  fi
  rm -f "$s.out.again"
done
{
  echo "# regen: bash regen.sh"
  echo "# node: $(node --version)"
  echo "# packages: none (no npm install, no network)"
  echo "# platform: $(uname -srm)"
  echo "# tz: $(node -p 'Intl.DateTimeFormat().resolvedOptions().timeZone')"
  echo "# project: ../proj/clock.json, client.json, store.json, refactor.json, report.json, legacy.js, service.js, store-adapter.js; outputs printed to stdout"
  echo "# order: legacy, service, seam, narrow, report"
  cat "$body"
} > runs.log
rm -f "$body"
find . -maxdepth 1 -type f ! -name sha256sums.txt | sed 's|^\./||' | sort | xargs sha256sum > sha256sums.txt
