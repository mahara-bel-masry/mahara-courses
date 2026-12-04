# Lesson 1.2: two ways to get "average price" and "orders per customer". Both run; only one answers
# the question asked.
import sqlite3
from common import *
versions()
con = sqlite3.connect("run/clean.db")
print("average price per product, two ways:")
for p, a1, a2 in con.execute("SELECT product_id, ROUND(AVG(unit_price),2), "
    "ROUND(SUM(qty*unit_price)*1.0/SUM(qty),2) FROM orders GROUP BY 1 ORDER BY 1"):
    print(" ", p, "| average of the price column", a1, "| revenue divided by units", a2)
print("units sold per product:",
    con.execute("SELECT group_concat(product_id || ' ' || s, ' | ') FROM (SELECT product_id, "
        "SUM(qty) s FROM orders GROUP BY 1 ORDER BY 1)").fetchone()[0])
print("orders per customer, rows vs distinct days:")
for c, n, dd in con.execute("SELECT customer_id, COUNT(*), COUNT(DISTINCT order_date) FROM orders "
    "GROUP BY 1 ORDER BY 2 DESC, 1 LIMIT 4"): print(" ", c, "| order rows", n, "| distinct order days", dd)
print("a join that doubles revenue: orders joined to a lookup with a repeated product row")
con.execute("CREATE TEMP TABLE products(product_id TEXT, label TEXT)")
con.executemany("INSERT INTO products VALUES (?,?)", [("BAG", "bag"), ("BAG", "bag again"), ("PEN",
    "pen")])
print("  BAG revenue direct =",
    con.execute("SELECT SUM(qty*unit_price) FROM orders WHERE product_id='BAG'").fetchone()[0])
print("  BAG revenue after the join =",
    con.execute("SELECT SUM(o.qty*o.unit_price) FROM orders o JOIN products p ON "
        "p.product_id=o.product_id WHERE o.product_id='BAG'").fetchone()[0])
