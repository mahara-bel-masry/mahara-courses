# Lesson 1.1 part 4b: three more questions on the loaded table. Same data, same database.
import sqlite3, sys
print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version)
con = sqlite3.connect("run/shop.db")
print("q1: orders and revenue per customer")
for row in con.execute("SELECT customer_id, COUNT(*), ROUND(SUM(qty*unit_price),2) FROM orders "
    "GROUP BY customer_id ORDER BY 3 DESC"): print(" ", *row)
print("q2: the three busiest days by number of orders")
for row in con.execute("SELECT order_date, COUNT(*) FROM orders GROUP BY order_date ORDER BY 2 "
    "DESC, 1 LIMIT 3"): print(" ", *row)
print("q3: average order value overall")
print(" ", con.execute("SELECT ROUND(SUM(qty*unit_price)/COUNT(*),2) FROM orders").fetchone()[0])
print("q4: dates covered")
print(" ", *con.execute("SELECT MIN(order_date), MAX(order_date) FROM orders").fetchone())
