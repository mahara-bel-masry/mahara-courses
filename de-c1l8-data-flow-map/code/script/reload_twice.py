# Lesson 1.8: load the same files twice. Our load_raw replaces the tables; a naive append would double them.
import sqlite3
from common import versions
from pipe import load_raw, clean, serve
versions()
con = sqlite3.connect(":memory:")
load_raw(con, "data"); clean(con); serve(con)
first = con.execute("SELECT COUNT(*) FROM raw_orders").fetchone()[0], con.execute("SELECT SUM(revenue) FROM daily_revenue").fetchone()[0]
load_raw(con, "data"); clean(con); serve(con)
second = con.execute("SELECT COUNT(*) FROM raw_orders").fetchone()[0], con.execute("SELECT SUM(revenue) FROM daily_revenue").fetchone()[0]
print("after the first load (raw_orders rows, revenue):", first)
print("after the second load, same files:", second, "| same:", first == second)
# the naive version: append the file again without dropping the table
con.execute("INSERT INTO raw_orders SELECT line_no + 2008, order_id, customer_id, product_id, qty, order_date FROM raw_orders")
print("naive append of the same rows: raw_orders rows:", con.execute("SELECT COUNT(*) FROM raw_orders").fetchone()[0])
clean(con); serve(con)
print("after clean on the doubled table: clean rows", con.execute("SELECT COUNT(*) FROM clean_orders").fetchone()[0],
      "| rejected", con.execute("SELECT COUNT(*) FROM rejects").fetchone()[0],
      "| revenue", con.execute("SELECT SUM(revenue) FROM daily_revenue").fetchone()[0])
print("rejected as duplicate now:", con.execute("SELECT COUNT(*) FROM rejects WHERE reason = 'duplicate'").fetchone()[0])
