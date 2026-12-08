#!/usr/bin/env bash
set -eu
export TZ=Africa/Cairo
for f in ex_many ex_findall ex_nest ex_diff ex_suite; do
  node "$f.cjs" > "$f.out"
done
{
  echo "# regen: bash regen.sh"
  echo "# node: $(node -v)"
  echo "# packages: none (no npm install, no network)"
  echo "# platform: $(uname -s) $(uname -r) $(uname -m)"
  echo "# tz: $TZ"
  echo "# project: ../proj/ has four files: dom.js, list.js, suite.js and report.js; the shim is local code, outputs printed to stdout"
  echo "# timers: none; no experiment sets a timer, opens a server, makes a network call or starts a child process"
  echo "# order: many, findall, nest, diff, suite"
} > runs.log
for f in ex_many ex_findall ex_nest ex_diff ex_suite; do
  node "$f.cjs" > "/tmp/$f.second"
  if cmp -s "$f.out" "/tmp/$f.second"; then echo "same  $f.out" >> runs.log; else echo "DIFF  $f.out" >> runs.log; fi
done
ls -1 | grep -v "^sha256sums.txt$" | sort | xargs sha256sum > sha256sums.txt
