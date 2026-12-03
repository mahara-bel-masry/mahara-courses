#!/bin/sh
# regen.sh - regenerate every saved output of lesson 88 part 2 from scratch.
# Run from the folder that holds this file. Needs node, npm and the system
# Chrome on PATH. It installs the pinned devDependencies once (npm ci inside
# proj_e2e), rewrites the .out files and runs.log, removes node_modules
# again, then rewrites sha256sums.txt. The project sources are never modified.
set -e
if [ -x /tmp/node-v26.13.1-linux-x64/bin/node ]; then PATH=/tmp/node-v26.13.1-linux-x64/bin:$PATH; fi
export TZ=Africa/Cairo
(cd proj_e2e && npm ci >/dev/null 2>&1)
LOG=runs.log
: > "$LOG"
{
  echo "regen $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "node $(node --version)"
  echo "playwright $(node -e 'console.log(require("./proj_e2e/node_modules/@playwright/test/package.json").version)')"
  echo "chrome $(google-chrome --version)"
  echo "platform $(node -e 'console.log(process.platform, process.arch)')"
  echo "tz ${TZ:-unset}"
} >> "$LOG"
for s in fx_base fx_isolate fx_data fx_worker rt_retry tr_record tr_inspect exp_order exp_sleep exp_shared; do
  node "$s.cjs" > "$s.out"
  node "$s.cjs" > "/tmp/$s.second"
  if diff -q "$s.out" "/tmp/$s.second" >/dev/null; then
    echo "$s same" >> "$LOG"
  else
    echo "$s DIFF" >> "$LOG"
  fi
  rm -f "/tmp/$s.second"
done
rm -rf proj_e2e/node_modules
find . -type f ! -name sha256sums.txt | sort | xargs sha256sum > sha256sums.txt
echo "regen done"
