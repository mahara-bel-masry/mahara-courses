#!/bin/sh
# regen.sh - regenerate every saved output of lesson 86 part 2 from scratch.
# Run from the folder that holds this file. Needs node and npm on PATH.
# It installs the pinned devDependencies once (npm ci inside proj_mut),
# rewrites the .out files and runs.log, removes node_modules again, then
# rewrites sha256sums.txt. During mutation runs, mut_lib.cjs rewrites one
# project source line in place for each mutant and restores it in a finally
# block, so the shipped sources stay byte-identical to the originals.
set -e
if [ -x /tmp/node-v26.13.1-linux-x64/bin/node ]; then PATH=/tmp/node-v26.13.1-linux-x64/bin:$PATH; fi
export TZ=Africa/Cairo
(cd proj_mut && npm ci >/dev/null 2>&1)
LOG=runs.log
: > "$LOG"
{
  echo "regen $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "node $(node --version)"
  echo "vitest $(node -e 'console.log(require("./proj_mut/node_modules/vitest/package.json").version)')"
  echo "platform $(node -e 'console.log(process.platform, process.arch)')"
  echo "tz ${TZ:-unset}"
} >> "$LOG"
for s in mr_build mr_read mr_ops dm_mark dm_delta mt_gate exp_gate exp_stale exp_mark exp_skip; do
  node "$s.cjs" > "$s.out"
  node "$s.cjs" > "/tmp/$s.second"
  if diff -q "$s.out" "/tmp/$s.second" >/dev/null; then
    echo "$s same" >> "$LOG"
  else
    echo "$s DIFF" >> "$LOG"
  fi
  rm -f "/tmp/$s.second"
done
rm -rf proj_mut/node_modules
find . -type f ! -name sha256sums.txt | sort | xargs sha256sum > sha256sums.txt
echo "regen done"
