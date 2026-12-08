import sqlite3
from common import versions, rule, sqlite_con

versions()
rule("creating the child before the parent")
con = sqlite_con()
con.execute("PRAGMA foreign_keys = ON")
try:
    con.execute("CREATE TABLE lonely (id INTEGER PRIMARY KEY, "
                "parent_id INTEGER REFERENCES not_here(id))")
    print("the table was created although the parent table does not exist")
except sqlite3.Error as e:
    print("create rejected: %s: %s" % (type(e).__name__, e))
try:
    con.execute("INSERT INTO lonely VALUES (1, 1)")
    print("row accepted")
except sqlite3.Error as e:
    print("insert rejected: %s: %s" % (type(e).__name__, e))
print("tables in the file", con.execute(
    "SELECT count(*) FROM sqlite_master WHERE type = 'table'").fetchone()[0])
con.close()
