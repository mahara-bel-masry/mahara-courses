import sqlite3
from common import versions, rule, sqlite_con

versions()
rule("the constraint you write yourself")
con = sqlite_con()
con.execute("CREATE TABLE stock (id INTEGER PRIMARY KEY, "
            "qty INTEGER CHECK (qty > 0), "
            "city TEXT CHECK (city IN ('Cairo','Giza')))")
con.execute("INSERT INTO stock VALUES (1, 5, 'Cairo')")
print("a good row accepted, rows", con.execute("SELECT count(*) FROM stock").fetchone()[0])
for label, sql in (("qty zero", "INSERT INTO stock VALUES (2, 0, 'Cairo')"),
                   ("city outside the list", "INSERT INTO stock VALUES (3, 5, 'Tanta')")):
    try:
        con.execute(sql)
        print("%s accepted" % label)
    except sqlite3.IntegrityError as e:
        print("%s rejected: IntegrityError: %s" % (label, e))
print("rows after the two tries", con.execute("SELECT count(*) FROM stock").fetchone()[0])
con.close()
