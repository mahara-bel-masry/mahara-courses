# Lesson 1.1: read the rejected rows file like the sales team would. Group by reason, show each row.
import csv, sys, sqlite3, collections
print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version)
rows = list(csv.DictReader(open("run/rejected_rows.csv", newline="")))
print("rejected rows in file =", len(rows))
by = collections.defaultdict(list)
for r in rows: by[r["reason"]].append(r)
for reason, rs in sorted(by.items()):
    print("reason:", reason, "| count", len(rs))
    for r in rs: print("   order", r["order_id"], "| customer", repr(r["customer_id"]), "| product",
        r["product_id"], "| qty", repr(r["qty"]), "| price", repr(r["unit_price"]), "| date", repr(r["order_date"]))
