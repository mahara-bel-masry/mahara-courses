#!/usr/bin/env bash
set -eu
export TZ=Africa/Cairo
cd "$(dirname "$0")"
if [ ! -d node_modules/@playwright/test ]; then
  PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm install --no-audit --no-fund
fi
rm -rf ../.reports test-results
EXP="ex_repeat ex_tracefail ex_delay ex_scope ex_stable"
for f in $EXP; do
  node "$f.cjs" > "$f.out"
done
{
  echo "# regen: bash regen.sh"
  echo "# node: $(node -v)"
  echo "# packages: @playwright/test $(node -e "console.log(require('./node_modules/@playwright/test/package.json').version)") from npm, browser download skipped"
  echo "# browser: $(google-chrome --version | sed "s/ *$//")"
  echo "# platform: $(uname -s) $(uname -r) $(uname -m)"
  echo "# tz: $TZ"
  echo "# project: ../proj/ has six files: page.html, server.js, config.js, race.spec.js, stable.spec.js and scope.spec.js"
  echo "# processes: four experiments start the Playwright runner as a child process and the delay experiment starts the server itself; one run repeats every case three times with one retry; the config keeps the trace only when a case fails; one experiment measures the server delay itself"
  echo "# order: repeat, tracefail, delay, scope, stable"
} > runs.log
for f in $EXP; do
  node "$f.cjs" > "/tmp/$f.second"
  if cmp -s "$f.out" "/tmp/$f.second"; then echo "same  $f.out" >> runs.log; else echo "DIFF  $f.out" >> runs.log; fi
done
rm -rf test-results
find . -maxdepth 1 -type f ! -name sha256sums.txt -printf '%f\n' | sort | xargs sha256sum > sha256sums.txt
