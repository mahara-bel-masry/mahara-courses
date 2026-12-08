from common import versions, rule, sqlite_con
from seed import DDL, TABLES

versions()
rule("create the tables")
con = sqlite_con()
for stmt in DDL:
    con.execute(stmt)
con.commit()
print("tables", len(TABLES))
for name in TABLES:
    cols = con.execute("PRAGMA table_info(%s)" % name).fetchall()
    print("%-15s columns %d" % (name, len(cols)))
    for c in cols:
        print("   %-12s %-8s notnull %d pk %d" % (c["name"], c["type"], c["notnull"], c["pk"]))
con.close()
