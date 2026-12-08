from common import versions, rule, sqlite_con

versions()
rule("filter on a date stored as text")
con = sqlite_con()
for cond in ("order_date >= '2025-03-01'",
             "order_date >= '2025-03-01' AND order_date < '2025-04-01'",
             "order_date LIKE '2025-05%'"):
    n = con.execute("SELECT count(*) FROM orders WHERE " + cond).fetchone()[0]
    print("%-52s rows %d" % (cond, n))
print("first date in the table", con.execute(
    "SELECT min(order_date) FROM orders").fetchone()[0])
print("last date in the table", con.execute(
    "SELECT max(order_date) FROM orders").fetchone()[0])
con.close()
