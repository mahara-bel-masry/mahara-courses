# Lesson 1.8: follow single orders along the map, from the source line to the served table.
import sqlite3
from common import versions
versions()
con = sqlite3.connect("run/shop.db")
for oid in (1, 201, 250, 400):
    print(f"order {oid}:")
    for r in con.execute("SELECT line_no, customer_id, product_id, qty, order_date FROM raw_orders WHERE order_id = ? ORDER BY line_no", (str(oid),)):
        print("  raw_orders (line_no, customer, product, qty, date):", r)
    print("  clean_orders:", con.execute("SELECT customer_id, product_id, qty, order_date FROM clean_orders WHERE order_id = ?", (oid,)).fetchall())
    print("  rejects (line_no, reason):", con.execute("SELECT line_no, reason FROM rejects WHERE order_id = ? ORDER BY line_no", (str(oid),)).fetchall())
    print("  raw_payments amount:", con.execute("SELECT amount FROM raw_payments WHERE order_id = ?", (str(oid),)).fetchall())
    print("  payment_check (expected, paid, status):", con.execute("SELECT expected, paid, status FROM payment_check WHERE order_id = ?", (oid,)).fetchall())
