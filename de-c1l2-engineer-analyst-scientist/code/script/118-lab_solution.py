# Lesson 1.2 lab solution: a fifth analyst question (customers above two thousand) and a sanity
# check against the total.
import sqlite3
from common import *
versions()
con = sqlite3.connect("run/clean.db")
big = con.execute("SELECT customer_id, ROUND(SUM(qty*unit_price),2) FROM orders GROUP BY 1 HAVING "
    "SUM(qty*unit_price) > 2000 ORDER BY 2 DESC").fetchall()
print("q5 customers with revenue above 2000:", big)
share = sum(b[1] for b in big) / con.execute("SELECT SUM(qty*unit_price) FROM orders").fetchone()[0]
print("their share of total revenue =", round(share * 100, 1), "percent")
print("customers in table =",
    con.execute("SELECT COUNT(DISTINCT customer_id) FROM orders").fetchone()[0])
