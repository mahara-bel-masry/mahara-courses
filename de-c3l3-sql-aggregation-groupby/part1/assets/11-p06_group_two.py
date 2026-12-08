from common import versions, rule, sqlite_con

versions()
rule("two columns in the grouping")
con = sqlite_con()
one = con.execute("SELECT count(*) FROM (SELECT city FROM orders GROUP BY city)").fetchone()[0]
two = con.execute("SELECT count(*) FROM (SELECT city, status FROM orders GROUP BY city, status)").fetchone()[0]
print("groups by city", one)
print("groups by city and status", two)
big = con.execute("""SELECT count(*) FROM (SELECT city, status FROM orders
                      GROUP BY city, status HAVING count(*) > 2)""").fetchone()[0]
print("pairs with more than two orders", big)
con.close()
