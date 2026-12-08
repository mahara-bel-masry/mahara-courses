from common import versions, rule, sqlite_con

versions()
rule("filter the groups, not the rows")
con = sqlite_con()
print("cities with more than eight orders", con.execute(
    "SELECT count(*) FROM (SELECT city FROM orders GROUP BY city HAVING count(*) > 8)").fetchone()[0])
print("cities with revenue above a thousand", con.execute(
    "SELECT count(*) FROM (SELECT city FROM orders GROUP BY city HAVING sum(price*qty) > 1000)").fetchone()[0])
for r in con.execute("""SELECT city, count(*) n FROM orders GROUP BY city
                        HAVING count(*) > 8 ORDER BY n DESC""").fetchall():
    print("kept %-12s orders %d" % (r[0], r[1]))
con.close()
