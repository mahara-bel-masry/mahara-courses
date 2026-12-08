from common import versions, rule, sqlite_con

versions()
rule("one row per city")
con = sqlite_con()
rows = con.execute("""SELECT city, count(*) n, sum(qty) q, round(sum(price*qty),2) rev
                      FROM orders GROUP BY city ORDER BY n DESC, city""").fetchall()
for r in rows:
    print("%-12s orders %-3d qty %-5s revenue %s" % (r[0], r[1], r[2], r[3]))
print("groups returned", len(rows))
con.close()
