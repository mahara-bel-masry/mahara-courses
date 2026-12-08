from common import versions, rule, sqlite_con

versions()
rule("fill the gap in the query, not in the table")
con = sqlite_con()
print("rows with the city replaced", con.execute(
    "SELECT count(*) FROM (SELECT coalesce(city,'unknown') c FROM orders)").fetchone()[0])
print("rows labelled unknown", con.execute(
    "SELECT count(*) FROM orders WHERE coalesce(city,'unknown') = 'unknown'").fetchone()[0])
print("groups by the replaced city", con.execute(
    "SELECT count(*) FROM (SELECT coalesce(city,'unknown') c FROM orders GROUP BY c)").fetchone()[0])
print("groups by the raw city", con.execute(
    "SELECT count(*) FROM (SELECT city FROM orders GROUP BY city)").fetchone()[0])
print("order by with nulls last", [r[0] for r in con.execute(
    "SELECT city FROM orders ORDER BY city IS NULL, city LIMIT 5").fetchall()])
con.close()
