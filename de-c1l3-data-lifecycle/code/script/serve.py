# Lesson 1.3 stage four: serve. A report for people and two files for other systems.
import sqlite3, csv, json
from common import versions
versions()
con = sqlite3.connect("run/lifecycle.db")
rows = con.execute("SELECT product_id, COUNT(DISTINCT order_id), ROUND(SUM(qty*unit_price),2) FROM lines GROUP BY "
    "product_id ORDER BY 3 DESC").fetchall()
for r in rows: print(" ", r)
print("total revenue:", con.execute("SELECT ROUND(SUM(qty*unit_price),2) FROM lines").fetchone()[0])
with open("run/served_products.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["product_id", "orders", "revenue"]); w.writerows(rows)
json.dump([{"product_id": p, "orders": n, "revenue": v} for p, n, v in rows], open("run/served_products.json",
    "w"), indent=2)
back = json.load(open("run/served_products.json"))
print("json file reads back:", len(back), "products | first:", back[0])
print("csv lines:", len(open("run/served_products.csv").read().splitlines()))
