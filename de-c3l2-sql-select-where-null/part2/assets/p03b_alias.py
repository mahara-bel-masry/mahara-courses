from common import versions, rule, sqlite_con

versions()
rule("a name for the column and a column built from two")
con = sqlite_con()
cur = con.execute("SELECT order_id AS id, price AS unit_price FROM orders")
print("column names by alias", [d[0] for d in cur.description])
print("rows by alias", len(cur.fetchall()))
cur = con.execute("SELECT price * qty AS line_total FROM orders")
print("column names by expression", [d[0] for d in cur.description])
print("rows with a line total", con.execute(
    "SELECT count(*) FROM orders WHERE price * qty IS NOT NULL").fetchone()[0])
print("first three line totals", [round(r[0], 2) for r in con.execute(
    "SELECT price * qty FROM orders ORDER BY order_id LIMIT 3").fetchall()])
print("orders whose line total passes a hundred", con.execute(
    "SELECT count(*) FROM orders WHERE price * qty > 100").fetchone()[0])
con.close()
