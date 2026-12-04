# Lesson 1.4: are the two results the same? Compare the tables from etl.py and elt.py.
import duckdb
from common import versions
versions()
con = duckdb.connect()
con.execute("ATTACH 'run/etl.duckdb' AS e (READ_ONLY)")
con.execute("ATTACH 'run/elt.duckdb' AS t (READ_ONLY)")
q = lambda s: con.execute(s).fetchone()[0]
for tb in ("orders", "rejects"):
    a, b = q(f"SELECT COUNT(*) FROM e.{tb}"), q(f"SELECT COUNT(*) FROM t.{tb}")
    only_e = q(f"SELECT COUNT(*) FROM (SELECT * FROM e.{tb} EXCEPT SELECT * FROM t.{tb})")
    only_t = q(f"SELECT COUNT(*) FROM (SELECT * FROM t.{tb} EXCEPT SELECT * FROM e.{tb})")
    print(tb, ": etl", a, "| elt", b, "| only in etl", only_e, "| only in elt", only_t)
print("reject lines in elt:",
    [r[0] for r in con.execute("SELECT src_line FROM t.rejects ORDER BY src_line").fetchall()])
print("column types, etl orders:", [(r[0], r[1]) for r in con.execute("DESCRIBE e.orders").fetchall()])
print("column types, elt orders:", [(r[0], r[1]) for r in con.execute("DESCRIBE t.orders").fetchall()])
for db in ("e", "t"):
    print(db, "revenue by product:", con.execute(
        f"SELECT product_id, ROUND(SUM(qty*unit_price), 2) FROM {db}.orders "
        "GROUP BY 1 ORDER BY 2 DESC, 1").fetchall())
print("total revenue etl:", q("SELECT ROUND(SUM(qty*unit_price), 2) FROM e.orders"), "| elt:",
    q("SELECT ROUND(SUM(qty*unit_price), 2) FROM t.orders"))
print("tables in etl:",
    sorted(r[0] for r in con.execute("SELECT table_name FROM duckdb_tables() WHERE database_name='e'").fetchall()))
print("tables in elt:",
    sorted(r[0] for r in con.execute("SELECT table_name FROM duckdb_tables() WHERE database_name='t'").fetchall()))
