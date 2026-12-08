import sqlite3
from common import versions, rule, sqlite_con

versions()
rule("the primary key refuses a second row")
con = sqlite_con()
before = con.execute("SELECT count(*) FROM customers").fetchone()[0]
try:
    con.execute("INSERT INTO customers VALUES (1,'Reem','Cairo')")
    print("duplicate id accepted")
except sqlite3.IntegrityError as e:
    print("duplicate id rejected: IntegrityError: %s" % e)
after = con.execute("SELECT count(*) FROM customers").fetchone()[0]
print("customers before %d after %d" % (before, after))

print("a null in an integer primary key is not a null")
con.execute("CREATE TABLE demo_pk (id INTEGER PRIMARY KEY, label TEXT)")
for label in ("first", "second"):
    con.execute("INSERT INTO demo_pk (label) VALUES (?)", (label,))
for r in con.execute("SELECT id, label FROM demo_pk").fetchall():
    print("   row %d %s" % (r[0], r[1]))

print("the not null column refuses a null")
try:
    con.execute("INSERT INTO customers VALUES (9,NULL,'Cairo')")
    print("null name accepted")
except sqlite3.IntegrityError as e:
    print("null name rejected: IntegrityError: %s" % e)
con.rollback()
con.close()
