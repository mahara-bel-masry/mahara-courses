# Lesson 1.3 lab: two reports from the db itself. Rejects by reason and source, and revenue by order date.
import sqlite3
from common import versions
versions()
con = sqlite3.connect("run/lifecycle.db")
print("rejects by source and reason:")
for r in con.execute("SELECT source, SUBSTR(reason, 1, 18) AS why, COUNT(*) FROM rejects "
                     "GROUP BY 1, 2 ORDER BY 1, 3 DESC, 2"):
    print(" ", r)
print("date range in lines:", con.execute("SELECT MIN(order_date), MAX(order_date) FROM lines").fetchone())
print("days with orders:", con.execute("SELECT COUNT(DISTINCT order_date) FROM lines").fetchone()[0])
print("top three days by revenue:")
for r in con.execute("SELECT order_date, ROUND(SUM(qty*unit_price), 2) FROM lines GROUP BY 1 ORDER BY 2 DESC, 1 "
    "LIMIT 3"):
    print(" ", r)
