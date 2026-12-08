import sqlite3
from common import versions, rule, sqlite_con

versions()
rule("what happens to the children when the parent goes")
con = sqlite_con()
con.execute("PRAGMA foreign_keys = ON")
print("foreign keys setting", con.execute("PRAGMA foreign_keys").fetchone()[0])
print("orders for customer one before", con.execute(
    "SELECT count(*) FROM orders WHERE customer_id = 1").fetchone()[0])
try:
    con.execute("DELETE FROM customers WHERE customer_id = 1")
    print("customer deleted, orders left behind")
except sqlite3.IntegrityError as e:
    print("customer delete rejected: IntegrityError: %s" % e)
print("orders for customer one after", con.execute(
    "SELECT count(*) FROM orders WHERE customer_id = 1").fetchone()[0])

con.execute("CREATE TABLE parent_c (id INTEGER PRIMARY KEY)")
con.execute("CREATE TABLE child_c (id INTEGER PRIMARY KEY, "
            "parent_id INTEGER REFERENCES parent_c(id) ON DELETE CASCADE)")
con.execute("INSERT INTO parent_c VALUES (1)")
con.executemany("INSERT INTO child_c VALUES (?,1)", [(1,), (2,), (3,)])
print("children before the delete", con.execute("SELECT count(*) FROM child_c").fetchone()[0])
con.execute("DELETE FROM parent_c WHERE id = 1")
print("children after the delete", con.execute("SELECT count(*) FROM child_c").fetchone()[0])
con.close()
