# Lesson 1.2, job two: the Data Analyst. Input = a table (path from the command line). Output =
# answers to business questions.
import sqlite3, sys
from common import *
versions()
db = sys.argv[1]; print("database:", db)
con = sqlite3.connect(db)
print("q1 total revenue and orders:",
    con.execute("SELECT ROUND(SUM(qty*unit_price),2), COUNT(*) FROM orders").fetchone())
print("q2 top product by revenue:",
    con.execute("SELECT product_id, ROUND(SUM(qty*unit_price),2) FROM orders GROUP BY 1 ORDER BY 2 "
        "DESC LIMIT 1").fetchone())
print("q3 revenue by week number (strftime %W, week starts Monday):")
for w, n, rev in con.execute("SELECT strftime('%W', order_date), COUNT(*), "
    "ROUND(SUM(qty*unit_price),2) FROM orders GROUP BY 1 ORDER BY 1"): print("  week", w, n, "orders", rev)
print("q4 customers with a blank id:",
    con.execute("SELECT COUNT(*) FROM orders WHERE customer_id = ''").fetchone()[0],
        "| rows with qty <= 0:",
            con.execute("SELECT COUNT(*) FROM orders WHERE qty <= 0").fetchone()[0])
