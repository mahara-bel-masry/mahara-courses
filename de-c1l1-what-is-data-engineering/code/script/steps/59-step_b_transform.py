# Lesson 1.1 step B: Extract + Transform. Only count the reasons, nothing is loaded yet.
import csv, sys, sqlite3, datetime, collections
print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version)
rows = list(csv.DictReader(open("data/orders_raw.csv", newline="")))
good, why, seen = 0, collections.Counter(), set()
for r in rows:
    reason = None
    if r["order_id"] in seen: reason = "duplicate order_id"
    elif not r["customer_id"]: reason = "missing customer_id"
    else:
        try:
            q = int(r["qty"]); p = float(r["unit_price"]); datetime.date.fromisoformat(r["order_date"])
            if q <= 0: reason = "qty not positive"
        except ValueError:
            reason = "bad number or date"
    if reason: why[reason] += 1
    else: seen.add(r["order_id"]); good += 1
print("good =", good, "| rejected =", sum(why.values()))
for k, v in why.items(): print(" ", k, v)
