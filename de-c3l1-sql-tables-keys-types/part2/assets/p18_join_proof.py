from common import versions, rule, sqlite_con

versions()
rule("prove the relations with a join")
con = sqlite_con()
print("orders joined with customers", con.execute(
    "SELECT count(*) FROM orders o JOIN customers c ON c.customer_id = o.customer_id").fetchone()[0])
print("distinct customers in that join", con.execute(
    "SELECT count(DISTINCT o.customer_id) FROM orders o JOIN customers c "
    "ON c.customer_id = o.customer_id").fetchone()[0])
print("rows from orders joined with items", con.execute(
    "SELECT count(*) FROM orders o JOIN order_items i ON i.order_id = o.order_id").fetchone()[0])
print("distinct orders in that join", con.execute(
    "SELECT count(DISTINCT o.order_id) FROM orders o JOIN order_items i "
    "ON i.order_id = o.order_id").fetchone()[0])
print("distinct products in that join", con.execute(
    "SELECT count(DISTINCT i.product_id) FROM orders o JOIN order_items i "
    "ON i.order_id = o.order_id").fetchone()[0])
con.close()
