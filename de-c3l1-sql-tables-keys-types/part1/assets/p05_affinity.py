from common import versions, rule, sqlite_con

versions()
rule("the same values in a column declared integer")
con = sqlite_con()
con.execute("CREATE TABLE typed (v INTEGER)")
rows = [123, "123", "abc", 12.5, "12.5"]
for r in rows:
    con.execute("INSERT INTO typed VALUES (?)", (r,))
for sent, r in zip(rows, con.execute("SELECT v, typeof(v) FROM typed").fetchall()):
    print("sent %-7r stored %-7r type %s" % (sent, r[0], r[1]))
con.close()
