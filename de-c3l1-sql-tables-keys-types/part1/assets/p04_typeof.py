from common import versions, rule, sqlite_con

versions()
rule("the column with no type takes anything")
con = sqlite_con()
con.execute("CREATE TABLE loose (v)")
rows = [123, "123", "abc", 12.5, None]
con.executemany("INSERT INTO loose VALUES (?)", [(r,) for r in rows])
for r in con.execute("SELECT v, typeof(v) FROM loose").fetchall():
    print("sent %-7r stored %-7r type %s" % (r[0], r[0], r[1]))
con.close()
