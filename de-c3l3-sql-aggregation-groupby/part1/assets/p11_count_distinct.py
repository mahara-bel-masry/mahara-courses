from common import versions, rule, sqlite_con

versions()
rule("count distinct inside one query")
con = sqlite_con()
print("count distinct city", con.execute("SELECT count(DISTINCT city) FROM orders").fetchone()[0])
print("count city", con.execute("SELECT count(city) FROM orders").fetchone()[0])
print("count star", con.execute("SELECT count(*) FROM orders").fetchone()[0])
print("distinct status", con.execute("SELECT count(DISTINCT status) FROM orders").fetchone()[0])
print("count status", con.execute("SELECT count(status) FROM orders").fetchone()[0])
con.close()
