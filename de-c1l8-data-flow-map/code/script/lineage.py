# Lesson 1.8: from one number in daily_revenue back to the raw line numbers it came from.
import sqlite3
from common import versions
versions()
con = sqlite3.connect("run/shop.db")
day = "2026-11-03"
rev = con.execute("SELECT orders, revenue FROM daily_revenue WHERE day = ?", (day,)).fetchone()
print("daily_revenue for", day, "(orders, revenue):", rev)
lines = con.execute("""SELECT r.line_no, r.order_id, r.product_id, r.qty, p.price FROM raw_orders r
    JOIN clean_orders c ON c.order_id = CAST(r.order_id AS INTEGER) JOIN raw_products p ON p.product_id = r.product_id
    WHERE c.order_date = ? AND r.line_no NOT IN (SELECT line_no FROM rejects) ORDER BY r.line_no""", (day,)).fetchall()
print("raw lines behind it:", len(lines), "| first line", lines[0][0], "| last line", lines[-1][0])
total = sum(int(l[3]) * int(l[4]) for l in lines)
print("sum of qty * price over those lines:", total, "| equals daily_revenue:", total == rev[1])
print("first three lines (line_no, order, product, qty, price):")
for l in lines[:3]: print(" ", l)
print("same day, rows in rejects:", con.execute(
    "SELECT COUNT(*) FROM rejects j JOIN raw_orders r ON r.line_no = j.line_no WHERE r.order_date = ?", (day,)).fetchone()[0])
