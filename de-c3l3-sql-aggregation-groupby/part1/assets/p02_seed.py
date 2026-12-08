from common import versions, rule, sqlite_con
from seed import DDL, rows

versions()
rule("create and fill the orders table")
con = sqlite_con()
con.execute("DROP TABLE IF EXISTS orders")
con.execute(DDL)
con.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?)", rows())
con.commit()
print("rows in the table", con.execute("SELECT count(*) FROM orders").fetchone()[0])
print("columns", len(con.execute("SELECT * FROM orders").description))
print("cities", con.execute("SELECT count(DISTINCT city) FROM orders").fetchone()[0])
print("statuses", con.execute("SELECT count(DISTINCT status) FROM orders").fetchone()[0])
con.close()
