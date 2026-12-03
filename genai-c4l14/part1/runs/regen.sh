#!/bin/sh
# regen.sh - regenerate every saved output of lesson 90 part 1 from scratch.
# Run from the folder that holds this file. Needs node on PATH. Each script
# launches the server with the inspector, prints only stable lines, and gets
# run twice; the second run must match the first byte for byte.
set -e
if [ -x /tmp/node-v26.13.1-linux-x64/bin/node ]; then PATH=/tmp/node-v26.13.1-linux-x64/bin:$PATH; fi
export TZ=Africa/Cairo
for s in dv_boot dv_break dv_step dv_watch dv_cond dv_exc dv_repl exp_frame exp_url exp_race; do
  node "$s.cjs" > "$s.out"
  node "$s.cjs" > "/tmp/$s.second"
  if diff -q "$s.out" "/tmp/$s.second" >/dev/null; then
    echo "$s same"
  else
    echo "$s DIFF"
  fi
  rm -f "/tmp/$s.second"
done
