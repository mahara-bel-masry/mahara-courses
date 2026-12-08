import sqlite3
import duckdb
from common import versions, rule, sqlite_con
from seed import DDL

versions()
rule("a child row with no parent")
con = sqlite_con()
con.commit()
print("sqlite foreign_keys setting before", con.execute("PRAGMA foreign_keys").fetchone()[0])
try:
    con.execute("INSERT INTO orders VALUES (99, 42, '2025-06-01', 10.0)")
    print("orphan order accepted while the setting is off")
except sqlite3.IntegrityError as e:
    print("orphan order rejected: %s" % e)
print("orders in the file now", con.execute("SELECT count(*) FROM orders").fetchone()[0])
con.execute("DELETE FROM orders WHERE order_id = 99")
con.commit()
print("orders after removing it", con.execute("SELECT count(*) FROM orders").fetchone()[0])
con.execute("PRAGMA foreign_keys = ON")
print("sqlite foreign_keys setting after", con.execute("PRAGMA foreign_keys").fetchone()[0])
try:
    con.execute("INSERT INTO orders VALUES (99, 42, '2025-06-01', 10.0)")
    print("orphan order accepted while the setting is on")
except sqlite3.IntegrityError as e:
    print("orphan order rejected: IntegrityError: %s" % e)
con.close()

dcon = duckdb.connect()
print("the duckdb check runs in memory")
for stmt in DDL:
    dcon.execute(stmt)
dcon.execute("INSERT INTO customers VALUES (1,'Nour','Cairo')")
try:
    dcon.execute("INSERT INTO orders VALUES (99, 42, '2025-06-01', 10.0)")
    print("duckdb orphan order accepted")
except Exception as e:
    print("duckdb orphan order rejected: %s" % type(e).__name__)
print("duckdb orders in the file", dcon.execute("SELECT count(*) FROM orders").fetchone()[0])
dcon.close()
