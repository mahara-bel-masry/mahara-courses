from common import versions, rule, sqlite_con

versions()
rule("does the shape hold")
con = sqlite_con()
con.execute("PRAGMA foreign_keys = ON")
q = {
    "orders with no customer": "SELECT count(*) FROM orders o LEFT JOIN customers c "
                               "ON c.customer_id = o.customer_id WHERE c.customer_id IS NULL",
    "customers with more than one profile": "SELECT count(*) FROM (SELECT customer_id "
                                            "FROM customer_profile GROUP BY customer_id "
                                            "HAVING count(*) > 1)",
    "duplicate pairs in order_items": "SELECT count(*) FROM (SELECT order_id, product_id "
                                      "FROM order_items GROUP BY order_id, product_id "
                                      "HAVING count(*) > 1)",
    "orders with no items": "SELECT count(*) FROM orders o LEFT JOIN order_items i "
                            "ON i.order_id = o.order_id WHERE i.order_id IS NULL",
}
for label, sql in q.items():
    print("%-38s %d" % (label, con.execute(sql).fetchone()[0]))
con.close()
