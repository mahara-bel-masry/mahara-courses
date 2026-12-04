# Lesson 1.3 lab: the fix loop. Take one rejected csv row, fix it in a copy of the file, and count again.
import csv
from common import versions, read_raw, split_rows
versions()
rows = read_raw("data/orders_raw.csv")
good, bad = split_rows(rows)
print("original: kept", len(good), "rejected", len(bad))
for oid, why in bad:
    print("  order", oid, "->", why)
fixed = [dict(r) for r in rows]
for r in fixed:
    if not r["customer_id"]:
        print("fixing the row of order", r["order_id"], ": customer_id was empty, set to CX (invented)")
        r["customer_id"] = "CX"
with open("run/orders_raw_fixed.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(fixed)
good2, bad2 = split_rows(read_raw("run/orders_raw_fixed.csv"))
print("after the fix: kept", len(good2), "rejected", len(bad2), "| kept + rejected =", len(good2) + len(bad2))
print("original file untouched, same row count:", len(read_raw("data/orders_raw.csv")) == len(rows))
