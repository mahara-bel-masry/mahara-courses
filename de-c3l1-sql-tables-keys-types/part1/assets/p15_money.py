from common import versions, rule, sqlite_con

versions()
rule("money as a real number and money as cents")
con = sqlite_con()
con.execute("CREATE TABLE money_real (id INTEGER PRIMARY KEY, amount REAL)")
con.execute("CREATE TABLE money_cents (id INTEGER PRIMARY KEY, amount_cents INTEGER)")
cents = 10
for i in (1, 2, 3):
    con.execute("INSERT INTO money_real VALUES (?, ?)", (i, cents / 100))
    con.execute("INSERT INTO money_cents VALUES (?, ?)", (i, cents))
print("rows in each table", con.execute("SELECT count(*) FROM money_real").fetchone()[0])
total_real = con.execute("SELECT sum(amount) FROM money_real").fetchone()[0]
total_cents = con.execute("SELECT sum(amount_cents) FROM money_cents").fetchone()[0]
print("each row holds %d cents" % cents)
print("sum as real", repr(total_real))
print("sum as cents", total_cents)
print("sum as cents divided by a hundred", total_cents / 100)
con.close()
