from common import versions, rule, sqlite_con

versions()
rule("limit and offset")
con = sqlite_con()
print("first five by id", [r[0] for r in con.execute(
    "SELECT order_id FROM orders ORDER BY order_id LIMIT 5").fetchall()])
print("next five by id", [r[0] for r in con.execute(
    "SELECT order_id FROM orders ORDER BY order_id LIMIT 5 OFFSET 5").fetchall()])
print("rows with limit five", con.execute(
    "SELECT count(*) FROM (SELECT * FROM orders ORDER BY order_id LIMIT 5)").fetchone()[0])
print("rows in the table", con.execute("SELECT count(*) FROM orders").fetchone()[0])
print("top three by price", [r[0] for r in con.execute(
    "SELECT order_id FROM orders ORDER BY price DESC LIMIT 3").fetchall()])
con.close()
