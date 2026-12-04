# Lesson 1.8, stage three: build the tables the shop owner reads, and check each clean order against its payment.
import sqlite3
from common import versions
from pipe import serve
versions()
con = sqlite3.connect("run/shop.db")
serve(con)
print("daily_revenue days:", con.execute("SELECT COUNT(*) FROM daily_revenue").fetchone()[0],
      "| orders:", con.execute("SELECT SUM(orders) FROM daily_revenue").fetchone()[0],
      "| revenue:", con.execute("SELECT SUM(revenue) FROM daily_revenue").fetchone()[0])
print("first three days:", con.execute("SELECT * FROM daily_revenue LIMIT 3").fetchall())
print("top_products (product, units, revenue):")
for r in con.execute("SELECT * FROM top_products"): print(" ", r)
print("payment_check by status:", con.execute("SELECT status, COUNT(*) FROM payment_check GROUP BY status ORDER BY status").fetchall())
print("first amount_differs (order, expected, paid):",
      con.execute("SELECT order_id, expected, paid FROM payment_check WHERE status = 'amount_differs' LIMIT 2").fetchall())
