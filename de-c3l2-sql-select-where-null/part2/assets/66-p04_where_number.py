from common import versions, rule, sqlite_con

versions()
rule("filter on a number")
con = sqlite_con()
for cond in ("qty > 5", "qty >= 5", "qty = 5", "qty <> 5", "qty BETWEEN 3 AND 6"):
    n = con.execute("SELECT count(*) FROM orders WHERE " + cond).fetchone()[0]
    print("%-20s rows %d" % (cond, n))
print("rows where qty is null", con.execute(
    "SELECT count(*) FROM orders WHERE qty IS NULL").fetchone()[0])
con.close()
