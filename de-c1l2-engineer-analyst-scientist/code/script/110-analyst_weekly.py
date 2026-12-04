# Lesson 1.2: week over week change, with a window function, on the clean table. The partial week is
# marked.
import sqlite3
from common import *
versions()
con = sqlite3.connect("run/clean.db")
q = """SELECT w, rev, days, rev - LAG(rev) OVER (ORDER BY w) AS change, SUM(rev) OVER (ORDER BY w) AS running
       FROM (SELECT strftime('%W', order_date) w, ROUND(SUM(qty*unit_price),2) rev,
           COUNT(DISTINCT order_date) days FROM orders GROUP BY 1) ORDER BY w"""
print("week | revenue | days with orders | change from the week before | running total")
for r in con.execute(q): print(" ", *r)
print("customers in clean table =",
    con.execute("SELECT COUNT(DISTINCT customer_id) FROM orders").fetchone()[0],
        "| customers in careless table =",
            sqlite3.connect("run/careless.db").execute("SELECT COUNT(DISTINCT customer_id) FROM "
                "orders").fetchone()[0])
print("careless customer ids:",
    [r[0] for r in sqlite3.connect("run/careless.db").execute("SELECT DISTINCT customer_id FROM "
        "orders ORDER BY 1")])
