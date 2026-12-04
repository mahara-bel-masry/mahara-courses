# Lesson 1.8: for each day, how many raw rows came in, how many reached clean_orders, how many were rejected.
import sqlite3
from common import versions
versions()
con = sqlite3.connect("run/shop.db")
rows = con.execute("""SELECT r.order_date, COUNT(*), SUM(j.line_no IS NULL), SUM(j.line_no IS NOT NULL)
    FROM raw_orders r LEFT JOIN rejects j ON j.line_no = r.line_no
    WHERE r.order_date GLOB '2026-11-[0-3][0-9]' GROUP BY r.order_date ORDER BY r.order_date""").fetchall()
print("days with a valid-looking date:", len(rows))
print("raw rows on those days:", sum(r[1] for r in rows), "| clean:", sum(r[2] for r in rows), "| rejected:", sum(r[3] for r in rows))
print("day with the most rejected rows:", max(rows, key=lambda r: (r[3], r[0])))
print("days with no rejected row:", sum(1 for r in rows if r[3] == 0))
print("first three days (day, raw, clean, rejected):")
for r in rows[:3]: print(" ", r)
print("raw rows whose date text is not in the valid-looking pattern:", con.execute(
    "SELECT COUNT(*) FROM raw_orders WHERE order_date NOT GLOB '2026-11-[0-3][0-9]'").fetchone()[0])
print("revenue per day, smallest and largest:", con.execute("SELECT MIN(revenue), MAX(revenue) FROM daily_revenue").fetchone())
