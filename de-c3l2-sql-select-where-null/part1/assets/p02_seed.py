from common import versions, rule, sqlite_con
from seed import DDL, ROWS

versions()
rule("create and fill the orders table")
con = sqlite_con()
con.execute(DDL)
con.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?)", ROWS)
con.commit()
print("rows in the table", con.execute("SELECT count(*) FROM orders").fetchone()[0])
print("columns", len(con.execute("PRAGMA table_info(orders)").fetchall()))
con.close()
