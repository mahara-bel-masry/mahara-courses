#!/usr/bin/env python3
"""C1 L5 lab: turn the stability table into pass/fail checks.

Reads the shipped lab log (smoke-prompt-stability-l5.log) and applies three
checks per configuration, so a regression fails a build instead of being
noticed by eye:
  dispersion  distinct answers must stay at or above a floor
  echo        an answer that repeats the prompt is not an answer
  length      answers must stay inside a character range
Thresholds are written here, before the log is read, not after.
"""
import re
import sys

LOG = "logs/smoke-prompt-stability-l5.log"
PROMPT_START = "اكتب في سطر واحد"
MIN_DISTINCT = 8
LEN_MIN, LEN_MAX = 20, 400

rows = []
for line in open(LOG, encoding="utf8"):
    m = re.match(r"^([ABC]) temp([\d.]+) wording(\d) summary: runs=(\d+) distinct=(\d+)/\d+ "
                 r"mean_jaccard=([\d.]+)", line)
    if m:
        rows.append({"cfg": m.group(1), "temp": m.group(2), "wording": m.group(3),
                     "runs": int(m.group(4)), "distinct": int(m.group(5)),
                     "mean_sim": float(m.group(6))})

answers = {}
for line in open(LOG, encoding="utf8"):
    m = re.match(r"^([ABC]) temp[\d.]+ wording\d run \d+: '(.*)'$", line)
    if m:
        answers.setdefault(m.group(1), []).append(m.group(2).replace("\\'", "'"))

print("== C1 L5 checks: thresholds written before reading the log", flush=True)
print(f"thresholds: min_distinct={MIN_DISTINCT} len={LEN_MIN}..{LEN_MAX}", flush=True)
failed = 0
for r in rows:
    outs = answers.get(r["cfg"], [])
    echoes = sum(1 for o in outs if o.startswith(PROMPT_START))
    short = [len(o) for o in outs if len(o) < LEN_MIN]
    long_ = [len(o) for o in outs if len(o) > LEN_MAX]
    c1 = r["distinct"] >= MIN_DISTINCT
    c2 = echoes == 0
    c3 = not short and not long_
    failed += (0 if c1 else 1) + (0 if c2 else 1) + (0 if c3 else 1)
    print(f"{r['cfg']} distinct={r['distinct']}/{r['runs']} echoes={echoes} "
          f"dispersion={'PASS' if c1 else 'FAIL'} echo={'PASS' if c2 else 'FAIL'} "
          f"length={'PASS' if c3 else 'FAIL'}", flush=True)
print(f"RESULT: {failed} failed checks over {len(rows)} configs", flush=True)
