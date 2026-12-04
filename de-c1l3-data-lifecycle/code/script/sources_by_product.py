# Lesson 1.3: where each product's orders came from, and whether any order has two lines of the same product.
import sqlite3
from common import versions
versions()
con = sqlite3.connect("run/lifecycle.db")
for p, s, n in con.execute("SELECT product_id, source, COUNT(DISTINCT order_id) FROM lines GROUP BY 1, 2 ORDER BY "
    "1, 2"):
    print(" ", p, s, n)
print("orders with two lines of the same product:",
    con.execute("SELECT COUNT(*) FROM (SELECT order_id, product_id FROM lines "
                "GROUP BY 1, 2 HAVING COUNT(*) > 1)").fetchone()[0])
