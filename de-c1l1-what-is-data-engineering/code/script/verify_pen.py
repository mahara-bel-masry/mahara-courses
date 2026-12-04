# Lesson 1.1: check the PEN line of the report by hand, straight from the raw file.
import csv, sys, sqlite3, datetime
print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version)
total_orders, total_rev = 0, 0.0
for r in csv.DictReader(open("data/orders_raw.csv", newline="")):
    if r["product_id"] != "PEN": continue
    try:
        q = int(r["qty"]); p = float(r["unit_price"]); datetime.date.fromisoformat(r["order_date"])
    except ValueError:
        print("skip", r["order_id"], "-> bad number or date"); continue
    total_orders += 1; total_rev += q * p
print("PEN orders", total_orders, "| PEN revenue", total_rev)
