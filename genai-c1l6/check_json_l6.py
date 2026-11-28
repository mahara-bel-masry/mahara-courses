#!/usr/bin/env python3
"""C1 L6 check: read the lab log and apply thresholds that are written BEFORE the log is read.

Two checks per configuration (10 runs each):
  validity: final=ok runs must be at least MIN_VALID
  content : content=ok runs must be at least MIN_CONTENT
Exit code 1 if any check fails.
"""
import re
import sys

MIN_VALID = 8
MIN_CONTENT = 8
LOG = sys.argv[1] if len(sys.argv) > 1 else "smoke-json-l6.log"

print("== C1 L6 checks: thresholds written before reading the log")
print(f"thresholds: min_valid={MIN_VALID}/10 min_content={MIN_CONTENT}/10")
failed = 0
for cfg in "ABC":
    rows = [l for l in open(LOG, encoding="utf8") if l.startswith(cfg + " run")]
    valid = sum(1 for l in rows if "final=ok" in l)
    content = sum(1 for l in rows if "content=ok" in l)
    v = "PASS" if valid >= MIN_VALID else "FAIL"
    c = "PASS" if content >= MIN_CONTENT else "FAIL"
    failed += (v == "FAIL") + (c == "FAIL")
    print(f"{cfg} valid={valid}/{len(rows)} content={content}/{len(rows)} validity={v} content_check={c}")
print(f"RESULT: {failed} failed checks over 3 configs")
sys.exit(1 if failed else 0)
