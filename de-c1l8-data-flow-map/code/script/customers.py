# Lesson 1.8: the customer side of the data: who is in clean_orders, and who is only in rejects.
import sqlite3
from common import versions
versions()
con = sqlite3.connect("run/shop.db")
q = lambda s: con.execute(s).fetchone()[0]
print("distinct customers in raw_orders:", q("SELECT COUNT(DISTINCT customer_id) FROM raw_orders"))
print("distinct customers in clean_orders:", q("SELECT COUNT(DISTINCT customer_id) FROM clean_orders"))
print("customers whose every order was rejected:", q("""SELECT COUNT(*) FROM (SELECT DISTINCT customer_id FROM raw_orders
    EXCEPT SELECT DISTINCT customer_id FROM clean_orders)"""))
print("orders per customer in clean_orders, smallest and largest:", con.execute(
    "SELECT MIN(n), MAX(n) FROM (SELECT COUNT(*) AS n FROM clean_orders GROUP BY customer_id)").fetchone())
print("top three customers by revenue (customer, orders, revenue):")
for r in con.execute("""SELECT o.customer_id, COUNT(*), SUM(o.qty * p.price) FROM clean_orders o JOIN raw_products p
    ON p.product_id = o.product_id GROUP BY o.customer_id ORDER BY 3 DESC, 1 LIMIT 3"""): print(" ", r)
print("customer ids that do not look like C and three digits:", q(
    "SELECT COUNT(*) FROM raw_orders WHERE customer_id NOT GLOB 'C[0-9][0-9][0-9]'"))
