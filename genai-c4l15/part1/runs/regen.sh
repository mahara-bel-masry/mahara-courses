#!/bin/sh
# regen.sh - regenerate every saved output of lesson 91 part 1 from scratch.
# Run from the folder that holds this file. Needs node on PATH. The three
# traces are re-captured from real crashes of the shipped shop code, then
# every reading script runs twice; the second run must match the first byte
# for byte.
set -e
if [ -x /tmp/node-v26.13.1-linux-x64/bin/node ]; then PATH=/tmp/node-v26.13.1-linux-x64/bin:$PATH; fi
export TZ=Africa/Cairo
node cap_traces.cjs > cap_traces.out
node cap_traces.cjs > /tmp/cap_traces.second
if diff -q cap_traces.out /tmp/cap_traces.second >/dev/null; then
  echo "cap_traces same"
else
  echo "cap_traces DIFF"
fi
rm -f /tmp/cap_traces.second
for s in tr_head tr_frame tr_app tr_chain exp_msg exp_top exp_root; do
  node "$s.cjs" > "$s.out"
  node "$s.cjs" > "/tmp/$s.second"
  if diff -q "$s.out" "/tmp/$s.second" >/dev/null; then
    echo "$s same"
  else
    echo "$s DIFF"
  fi
  rm -f "/tmp/$s.second"
done
