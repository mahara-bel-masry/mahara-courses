from common import versions, rule, sqlite_con

versions()
rule("count star, count column, and the average")
con = sqlite_con()
print("count star", con.execute("SELECT count(*) FROM orders").fetchone()[0])
print("count city", con.execute("SELECT count(city) FROM orders").fetchone()[0])
print("count qty", con.execute("SELECT count(qty) FROM orders").fetchone()[0])
print("count status", con.execute("SELECT count(status) FROM orders").fetchone()[0])
print("sum qty", con.execute("SELECT sum(qty) FROM orders").fetchone()[0])
print("avg qty", con.execute("SELECT avg(qty) FROM orders").fetchone()[0])
print("sum qty divided by all rows", con.execute(
    "SELECT sum(qty) * 1.0 / count(*) FROM orders").fetchone()[0])
print("sum qty divided by rows with a qty", con.execute(
    "SELECT sum(qty) * 1.0 / count(qty) FROM orders").fetchone()[0])
con.close()
