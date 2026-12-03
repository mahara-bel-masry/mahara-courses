#!/bin/sh
# regen.sh - regenerate every saved output of lesson 89 part 1 from scratch.
# Run from the folder that holds this file. Needs node and the system Chrome
# on PATH. Each script launches its own headless Chrome with a throwaway
# profile, prints only stable lines, and gets run twice; the second run must
# match the first byte for byte.
set -e
if [ -x /tmp/node-v26.13.1-linux-x64/bin/node ]; then PATH=/tmp/node-v26.13.1-linux-x64/bin:$PATH; fi
export TZ=Africa/Cairo
LOG=runs.log
: > "$LOG"
{
  echo "regen $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "node $(node --version)"
  echo "chrome $(google-chrome --version)"
  echo "platform $(node -e 'console.log(process.platform, process.arch)')"
  echo "tz ${TZ:-unset}"
} >> "$LOG"
for s in dv_open dv_net dv_break dv_step dv_watch dv_cond dv_session exp_guess exp_line exp_resume; do
  node "$s.cjs" > "$s.out"
  node "$s.cjs" > "/tmp/$s.second"
  if diff -q "$s.out" "/tmp/$s.second" >/dev/null; then
    echo "$s same" >> "$LOG"
  else
    echo "$s DIFF" >> "$LOG"
  fi
  rm -f "/tmp/$s.second"
done
find . -type f ! -name sha256sums.txt | sort | xargs sha256sum > sha256sums.txt
echo "regen done"
