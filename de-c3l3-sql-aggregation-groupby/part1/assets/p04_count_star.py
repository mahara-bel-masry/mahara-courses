from common import versions, rule, sqlite_con

versions()
rule("count star counts rows, count column counts values")
con = sqlite_con()
for col in ("*", "city", "qty", "status"):
    print("count %-8s" % col, con.execute("SELECT count(%s) FROM orders" % col).fetchone()[0])
print("rows in the table", con.execute("SELECT count(*) FROM orders").fetchone()[0])
con.close()
