from common import versions, rule, sqlite_con

versions()
rule("order by one column and by two")
con = sqlite_con()
print("cheapest first", [tuple(r) for r in con.execute(
    "SELECT order_id, price FROM orders ORDER BY price LIMIT 3").fetchall()])
print("most expensive first", [tuple(r) for r in con.execute(
    "SELECT order_id, price FROM orders ORDER BY price DESC LIMIT 3").fetchall()])
print("by city then by qty", [tuple(r) for r in con.execute(
    "SELECT city, qty FROM orders ORDER BY city, qty DESC LIMIT 4").fetchall()])
print("where does a null city sort", con.execute(
    "SELECT city FROM orders ORDER BY city LIMIT 1").fetchone()[0])
print("where does a null city sort when descending", con.execute(
    "SELECT city FROM orders ORDER BY city DESC LIMIT 1").fetchone()[0])
con.close()
