import sqlite3
from common import versions, rule, sqlite_con

versions()
rule("a date stored as text")
con = sqlite_con()
first = con.execute("SELECT order_date FROM orders ORDER BY order_date LIMIT 1").fetchone()[0]
last = con.execute("SELECT order_date FROM orders ORDER BY order_date DESC LIMIT 1").fetchone()[0]
print("first date by text order", first)
print("last date by text order", last)
print("orders with a date like year-month-day", con.execute(
    "SELECT count(*) FROM orders WHERE order_date LIKE '____-__-__'").fetchone()[0])
con.execute("INSERT INTO orders VALUES (13, 2, '15/03/2025', 10.0)")
print("orders after one row with another format", con.execute(
    "SELECT count(*) FROM orders").fetchone()[0])
print("first date by text order now", con.execute(
    "SELECT order_date FROM orders ORDER BY order_date LIMIT 1").fetchone()[0])
print("orders with a date like year-month-day now", con.execute(
    "SELECT count(*) FROM orders WHERE order_date LIKE '____-__-__'").fetchone()[0])
bad = con.execute("SELECT order_id, order_date FROM orders "
                  "WHERE order_date NOT LIKE '____-__-__'").fetchall()
for r in bad:
    print("   order %d has %s" % (r[0], r[1]))
print("last date by text order now", con.execute(
    "SELECT order_date FROM orders ORDER BY order_date DESC LIMIT 1").fetchone()[0])
con.execute("DELETE FROM orders WHERE order_id = 13")
con.commit()
print("orders after removing it", con.execute("SELECT count(*) FROM orders").fetchone()[0])
con.close()
