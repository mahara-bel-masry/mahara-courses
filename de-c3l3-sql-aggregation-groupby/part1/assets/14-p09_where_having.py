from common import versions, rule, sqlite_con

versions()
rule("where before the grouping, having after it")
con = sqlite_con()
print("rows kept by where", con.execute("SELECT count(*) FROM orders WHERE qty > 2").fetchone()[0])
print("groups after where", con.execute(
    "SELECT count(*) FROM (SELECT city FROM orders WHERE qty > 2 GROUP BY city)").fetchone()[0])
print("groups after having", con.execute(
    "SELECT count(*) FROM (SELECT city FROM orders GROUP BY city HAVING count(*) > 8)").fetchone()[0])
print("groups after both", con.execute(
    "SELECT count(*) FROM (SELECT city FROM orders WHERE qty > 2 GROUP BY city HAVING count(*) > 5)").fetchone()[0])
con.close()
