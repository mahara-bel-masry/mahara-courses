from common import versions, rule, sqlite_con

versions()
rule("three answers, not two")
con = sqlite_con()
for expr in ("NULL = NULL", "NULL = 1", "NULL <> 1", "NULL IS NULL", "NULL IS NOT NULL", "1 = 1"):
    print("%-16s -> %r" % (expr, con.execute("SELECT " + expr).fetchone()[0]))
print("rows where status is paid", con.execute(
    "SELECT count(*) FROM orders WHERE status = 'paid'").fetchone()[0])
print("rows where status is not paid", con.execute(
    "SELECT count(*) FROM orders WHERE status <> 'paid'").fetchone()[0])
print("rows where status is null", con.execute(
    "SELECT count(*) FROM orders WHERE status IS NULL").fetchone()[0])
print("rows in the table", con.execute("SELECT count(*) FROM orders").fetchone()[0])
con.close()
