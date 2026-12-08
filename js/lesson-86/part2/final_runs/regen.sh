#!/bin/sh
# Reproduce every run in this folder, in the order the lesson uses them.
set -e
cd "$(dirname "$0")"
for f in ex_nested ex_promises ex_cancel ex_infinite ex_leak ex_report; do
  echo "\$ node $f.cjs"
  node "$f.cjs"
  echo
done
