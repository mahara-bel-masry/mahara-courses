from common import versions, rule, sqlite_con

versions()
rule("filter on text")
con = sqlite_con()
for cond in ("city = 'Cairo'", "city <> 'Cairo'", "city LIKE 'A%'", "city LIKE '%a'",
             "city IN ('Cairo','Giza')"):
    n = con.execute("SELECT count(*) FROM orders WHERE " + cond).fetchone()[0]
    print("%-26s rows %d" % (cond, n))
print("rows with a null city", con.execute(
    "SELECT count(*) FROM orders WHERE city IS NULL").fetchone()[0])
con.close()
