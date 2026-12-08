#!/usr/bin/env bash
set -eu
export TZ=Africa/Cairo
cd "$(dirname "$0")"
if [ ! -d node_modules/@playwright/test ]; then
  PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm install --no-audit --no-fund
fi
rm -rf ../.reports test-results
EXP="ex_steps ex_steperror ex_tags ex_retries ex_report"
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
  echo "# project: ../proj/ has eight files: page.html, server.js, config.js, steps.spec.js, failstep.spec.js, race.spec.js, tags.spec.js and pair.spec.js"
  echo "# processes: five experiments start the Playwright runner as a child process; one run keeps the trace for a passing case and one keeps it for a failing step; one run reads the tags from the report and one changes retries from the command line"
  echo "# order: steps, steperror, tags, retries, report"
} > runs.log
for f in $EXP; do
  node "$f.cjs" > "/tmp/$f.second"
  if cmp -s "$f.out" "/tmp/$f.second"; then echo "same  $f.out" >> runs.log; else echo "DIFF  $f.out" >> runs.log; fi
done
rm -rf test-results
find . -maxdepth 1 -type f ! -name sha256sums.txt -printf '%f\n' | sort | xargs sha256sum > sha256sums.txt
