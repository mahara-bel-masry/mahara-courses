import os, sqlite3
from common import versions, rule, DATA
versions()
rule("running the same load twice must not double the rows")
db = os.path.join(DATA, "web.db")
c = sqlite3.connect(db)
before = c.execute("SELECT count(*) FROM products").fetchone()[0]
rows = c.execute("SELECT name, price, stock FROM products").fetchall()
c.executemany("INSERT OR IGNORE INTO products VALUES (?,?,?)", rows)
c.commit()
after = c.execute("SELECT count(*) FROM products").fetchone()[0]
print("rows before", before)
print("rows after second load", after)
print("duplicates added", after - before)
c.close()
