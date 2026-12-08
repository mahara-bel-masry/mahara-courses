#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
body=$(mktemp)
for s in ex_perf ex_block ex_throttle ex_coverage ex_report; do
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
  echo "# chrome: $(google-chrome --version)"
  echo "# packages: none (no npm install, no network)"
  echo "# platform: $(uname -srm)"
  echo "# tz: $(node -p 'Intl.DateTimeFormat().resolvedOptions().timeZone')"
  echo "# project: ../proj/app.js, probe.js, page.html, data.json, slow.json, config.js, server.js, cdp.js, expected.json; outputs printed to stdout"
  echo "# order: perf, block, throttle, coverage, report"
  cat "$body"
} > runs.log
rm -f "$body"
