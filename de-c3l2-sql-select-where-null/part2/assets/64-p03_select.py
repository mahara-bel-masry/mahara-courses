from common import versions, rule, sqlite_con

versions()
rule("select everything and select columns")
con = sqlite_con()
row = con.execute("SELECT * FROM orders").fetchone()
print("columns returned by star", len(row))
print("rows returned by star", con.execute("SELECT count(*) FROM (SELECT * FROM orders)").fetchone()[0])
two = con.execute("SELECT order_id, city FROM orders").fetchall()
print("columns returned by two named columns", len(two[0]))
print("rows returned by two named columns", len(two))
print("first row by id", con.execute(
    "SELECT order_id, city, qty, price, order_date, status FROM orders ORDER BY order_id LIMIT 1").fetchone()[:])
con.close()
