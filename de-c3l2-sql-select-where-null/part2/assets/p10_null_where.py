from common import versions, rule, sqlite_con

versions()
rule("null is not a value, it is an absence")
con = sqlite_con()
for cond in ("city = 'Cairo'", "city <> 'Cairo'", "city IS NULL", "city IS NOT NULL"):
    print("%-18s rows %d" % (cond, con.execute(
        "SELECT count(*) FROM orders WHERE " + cond).fetchone()[0]))
print("rows in the table", con.execute("SELECT count(*) FROM orders").fetchone()[0])
print("the two counts added", con.execute(
    "SELECT (SELECT count(*) FROM orders WHERE city = 'Cairo') + "
    "(SELECT count(*) FROM orders WHERE city <> 'Cairo')").fetchone()[0])
con.close()
