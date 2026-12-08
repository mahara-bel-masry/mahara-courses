from common import versions, rule, duck_con

versions()
rule("the same column in duckdb")
con = duck_con()
con.execute("CREATE TABLE typed (v INTEGER)")
for val in (123, "123"):
    con.execute("INSERT INTO typed VALUES (?)", (val,))
print("rows accepted", con.execute("SELECT count(*) FROM typed").fetchone()[0])
for label, val in (("abc", "abc"), ("12.5", "12.5")):
    try:
        con.execute("INSERT INTO typed VALUES (?)", (val,))
        got = con.execute("SELECT v, typeof(v) FROM typed ORDER BY rowid DESC LIMIT 1").fetchone()
        print("sent %-5s accepted, stored %r type %s" % (label, got[0], got[1]))
    except Exception as e:
        msg = str(e).split("\n")[0][:64]
        print("sent %-5s rejected: %s: %s" % (label, type(e).__name__, msg))
print("column type in the catalog:",
      con.execute("SELECT data_type FROM information_schema.columns "
                  "WHERE table_name='typed'").fetchone()[0])
con.close()
