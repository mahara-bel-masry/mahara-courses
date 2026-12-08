#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
body=$(mktemp)
for s in ex_attach ex_break ex_watch ex_exception ex_report; do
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
  echo "# browser: none (the inspector is inside node itself, no browser is opened)"
  echo "# packages: none (no npm install, no network)"
  echo "# platform: $(uname -srm)"
  echo "# tz: $(node -p 'Intl.DateTimeFormat().resolvedOptions().timeZone')"
  echo "# project: ../proj/config.js, data.json, expected.json, handler.js, server.js, cdp.js; outputs printed to stdout"
  echo "# order: attach, break, watch, exception, report"
  cat "$body"
} > runs.log
rm -f "$body"
