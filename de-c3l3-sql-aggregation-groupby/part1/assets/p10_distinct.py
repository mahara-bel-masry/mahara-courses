from common import versions, rule, sqlite_con

versions()
rule("distinct values and distinct pairs")
con = sqlite_con()
print("distinct cities", con.execute("SELECT count(DISTINCT city) FROM orders").fetchone()[0])
print("distinct statuses", con.execute("SELECT count(DISTINCT status) FROM orders").fetchone()[0])
print("distinct city and status pairs", con.execute(
    "SELECT count(*) FROM (SELECT DISTINCT city, status FROM orders)").fetchone()[0])
print("groups by city and status", con.execute(
    "SELECT count(*) FROM (SELECT city, status FROM orders GROUP BY city, status)").fetchone()[0])
print("distinct rows of city only", con.execute("SELECT count(*) FROM (SELECT DISTINCT city FROM orders)").fetchone()[0])
con.close()
