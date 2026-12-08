from common import versions, rule, sqlite_con

versions()
rule("the three shapes of relation")
con = sqlite_con()
print("one to many: one customer, many orders")
per = con.execute("SELECT c.customer_id, count(o.order_id) n FROM customers c "
                  "LEFT JOIN orders o ON o.customer_id = c.customer_id "
                  "GROUP BY c.customer_id ORDER BY c.customer_id").fetchall()
for r in per:
    print("   customer %d orders %d" % (r[0], r[1]))
print("   customers %d orders %d" % (
    con.execute("SELECT count(*) FROM customers").fetchone()[0],
    con.execute("SELECT count(*) FROM orders").fetchone()[0]))
print("many to many: orders and products through order_items")
print("   order_items rows %d" % con.execute("SELECT count(*) FROM order_items").fetchone()[0])
print("   distinct orders %d distinct products %d" % (
    con.execute("SELECT count(DISTINCT order_id) FROM order_items").fetchone()[0],
    con.execute("SELECT count(DISTINCT product_id) FROM order_items").fetchone()[0]))
print("   items in the biggest order %d" % con.execute(
    "SELECT max(n) FROM (SELECT count(*) n FROM order_items GROUP BY order_id)").fetchone()[0])
print("one to one: customer and profile")
print("   customers %d profiles %d pairs %d" % (
    con.execute("SELECT count(*) FROM customers").fetchone()[0],
    con.execute("SELECT count(*) FROM customer_profile").fetchone()[0],
    con.execute("SELECT count(*) FROM customers c JOIN customer_profile p "
                "ON p.customer_id = c.customer_id").fetchone()[0]))
con.close()
