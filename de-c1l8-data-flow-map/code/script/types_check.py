# Lesson 1.8: the raw tables keep everything as text. What does SQLite do when we multiply text by text?
import sqlite3
from common import versions
versions()
con = sqlite3.connect("run/shop.db")
print("typeof price in raw_products:", con.execute("SELECT DISTINCT typeof(price) FROM raw_products").fetchall())
print("typeof qty in raw_orders:", con.execute("SELECT DISTINCT typeof(qty) FROM raw_orders").fetchall())
print("typeof qty in clean_orders:", con.execute("SELECT DISTINCT typeof(qty) FROM clean_orders").fetchall())
print("'4' * '250' in SQL:", con.execute("SELECT '4' * '250'").fetchone()[0], "| typeof:", con.execute("SELECT typeof('4' * '250')").fetchone()[0])
print("'two' * '250' in SQL:", con.execute("SELECT 'two' * '250'").fetchone()[0])
print("'1005' = 1005 in SQL:", con.execute("SELECT '1005' = 1005").fetchone()[0], "| '1005' = '1005':", con.execute("SELECT '1005' = '1005'").fetchone()[0])
print("raw_payments amount typeof:", con.execute("SELECT DISTINCT typeof(amount) FROM raw_payments").fetchall())
print("revenue if the word qty rows were not rejected (qty counted as zero):",
      con.execute("SELECT SUM(r.qty * p.price) FROM raw_orders r JOIN raw_products p ON p.product_id = r.product_id WHERE r.qty = 'two'").fetchone()[0])
# does the join need the CAST? count the joined rows both ways
with_cast = con.execute("SELECT COUNT(*) FROM clean_orders o JOIN raw_payments y ON y.order_id = CAST(o.order_id AS TEXT)").fetchone()[0]
without_cast = con.execute("SELECT COUNT(*) FROM clean_orders o JOIN raw_payments y ON y.order_id = o.order_id").fetchone()[0]
print("clean_orders joined to raw_payments, with CAST:", with_cast, "| without CAST:", without_cast)
print("typeof order_id in raw_payments:", con.execute("SELECT DISTINCT typeof(order_id) FROM raw_payments").fetchall())
# a column declared INTEGER and the word 'two'
con.execute("CREATE TEMP TABLE t(qty INTEGER)")
con.execute("INSERT INTO t VALUES ('two')")
print("INTEGER column, insert 'two': no error | stored typeof:", con.execute("SELECT typeof(qty) FROM t").fetchone()[0])
try: int("two")
except ValueError as e: print("python int('two'):", e)
