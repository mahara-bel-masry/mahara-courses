from common import versions, rule, sqlite_con

versions()
rule("the empty city becomes its own group")
con = sqlite_con()
for r in con.execute("SELECT city, count(*) FROM orders GROUP BY city ORDER BY count(*) DESC").fetchall():
    print("group %-12s orders %d" % (r[0], r[1]))
print("groups by raw city", con.execute("SELECT count(*) FROM (SELECT city FROM orders GROUP BY city)").fetchone()[0])
print("groups after coalesce", con.execute(
    "SELECT count(*) FROM (SELECT coalesce(city,'unknown') c FROM orders GROUP BY c)").fetchone()[0])
con.close()
