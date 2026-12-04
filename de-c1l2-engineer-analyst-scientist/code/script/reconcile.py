# Lesson 1.2: reconcile the careless table against the clean table. Which rows explain the
# difference?
import sqlite3
from common import *
versions()
c = sqlite3.connect("run/clean.db"); d = sqlite3.connect("run/careless.db")
tc = c.execute("SELECT SUM(qty*unit_price), COUNT(*) FROM orders").fetchone()
td = d.execute("SELECT SUM(qty*unit_price), COUNT(*) FROM orders").fetchone()
print("clean:", tc, "| careless:", td, "| difference in revenue:", round(td[0] - tc[0], 2),
    "| difference in rows:", td[1] - tc[1])
clean_ids = {r[0] for r in c.execute("SELECT order_id FROM orders")}
extra = [r for r in d.execute("SELECT order_id, customer_id, product_id, qty, unit_price, "
    "order_date FROM orders")]
seen, unexplained = set(), []
total = 0.0
for r in extra:
    key = r[0]
    if key in clean_ids and key not in seen: seen.add(key); continue
    amount = r[3] * r[4]; total += amount
    why = "duplicate of an id already counted" if key in clean_ids else "not in clean table"
    print("  extra row", r, "| amount", amount, "|", why)
print("sum of the extra rows =", round(total, 2), "| matches the difference:", round(total,
    2) == round(td[0] - tc[0], 2))
