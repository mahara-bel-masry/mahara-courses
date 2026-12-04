# Lesson 1.2: switch the engineer's rules off one at a time and count how many bad rows get through.
import datetime
from common import *
versions()
rows = read_raw()
def run(rules):
    kept, seen, passed = 0, set(), []
    for r in rows:
        reason = None
        if "duplicate" in rules and r["order_id"] in seen: reason = "dup"
        elif "customer" in rules and not r["customer_id"]: reason = "cust"
        else:
            try:
                q = int(r["qty"])
                p = float(r["unit_price"]); datetime.date.fromisoformat(r["order_date"])
                if "qty" in rules and q <= 0: reason = "qty"
            except ValueError:
                if "convert" in rules: reason = "conv"
                else: q = None
        if reason is None: seen.add(r["order_id"]); passed.append(r["order_id"])
    return len(passed)
allr = {"duplicate", "customer", "qty", "convert"}
print("all four rules on: rows that pass =", run(allr))
for off in sorted(allr):
    n = run(allr - {off})
    print("rule off:", off, "| rows that pass =", n, "| extra rows let through =", n - run(allr))
print("all rules off: rows that pass =", run(set()))
