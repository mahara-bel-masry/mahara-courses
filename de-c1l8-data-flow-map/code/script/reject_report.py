# Lesson 1.8: what the owner can do with rejects: which rows could be fixed by a rule, and what they would add.
import sqlite3
from common import versions
versions()
con = sqlite3.connect("run/shop.db")
WORDS = {"one": 1, "two": 2, "three": 3, "four": 4}
print("qty values among bad_qty rejects:", con.execute(
    "SELECT r.qty, COUNT(*) FROM rejects j JOIN raw_orders r ON r.line_no = j.line_no WHERE j.reason = 'bad_qty' GROUP BY r.qty").fetchall())
fixable = con.execute("""SELECT r.line_no, r.order_id, r.product_id, r.qty FROM rejects j JOIN raw_orders r ON r.line_no = j.line_no
    WHERE j.reason = 'bad_qty' AND r.qty IN ('one', 'two', 'three', 'four') ORDER BY r.line_no""").fetchall()
print("bad_qty rows a word-to-number rule could fix:", len(fixable))
add = 0
for line_no, oid, prod, qty in fixable:
    price = con.execute("SELECT price FROM raw_products WHERE product_id = ?", (prod,)).fetchone()
    if price is not None: add += WORDS[qty] * int(price[0])
print("revenue those rows would add, if their dates were valid too:", add)
print("of those rows, how many also have a bad date:", con.execute("""SELECT COUNT(*) FROM raw_orders r WHERE r.line_no IN (%s)
    AND r.order_date NOT GLOB '2026-11-[0-3][0-9]'""" % ",".join(str(f[0]) for f in fixable)).fetchone()[0])
print("unknown_product rows by product text:", con.execute(
    "SELECT r.product_id, COUNT(*) FROM rejects j JOIN raw_orders r ON r.line_no = j.line_no WHERE j.reason = 'unknown_product' GROUP BY 1").fetchall())
print("duplicate rows identical to the row they repeat:", con.execute("""SELECT COUNT(*) FROM rejects j JOIN raw_orders d ON d.line_no = j.line_no
    JOIN raw_orders f ON f.order_id = d.order_id AND f.line_no = (SELECT MIN(line_no) FROM raw_orders WHERE order_id = d.order_id)
    WHERE j.reason = 'duplicate' AND f.customer_id = d.customer_id AND f.product_id = d.product_id AND f.qty = d.qty AND f.order_date = d.order_date""").fetchone()[0])
