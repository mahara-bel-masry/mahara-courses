# Lesson 1.2: more analyst questions on the clean table.
import sqlite3
from common import *
versions()
con = sqlite3.connect("run/clean.db")
print("q6 average order value per product:")
for p, n, avg in con.execute("SELECT product_id, COUNT(*), ROUND(SUM(qty*unit_price)/COUNT(*),2) "
    "FROM orders GROUP BY 1 ORDER BY 3 DESC"): print(" ", p, n, "orders", avg)
print("q7 orders per weekday (0 = Sunday ... 6 = Saturday, strftime %w):")
for d, n in con.execute("SELECT strftime('%w', order_date), COUNT(*) FROM orders GROUP BY 1 ORDER "
    "BY 1"): print(" ", d, n)
print("q8 share of revenue from the top product:",
    round(con.execute("SELECT SUM(qty*unit_price) FROM orders WHERE product_id='BAG'").fetchone()[0]
          / con.execute("SELECT SUM(qty*unit_price) FROM orders").fetchone()[0] * 100, 1), "percent")
