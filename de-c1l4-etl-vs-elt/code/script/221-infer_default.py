# Lesson 1.4: what DuckDB read_csv decides on its own for our file, and what we get with all_varchar.
import duckdb
from common import versions
versions()
con = duckdb.connect()
print("default read_csv:", [(r[0],
    r[1]) for r in con.execute("DESCRIBE SELECT * FROM read_csv('data/orders_raw.csv')").fetchall()])
print("rows read by default:", con.execute("SELECT COUNT(*) FROM read_csv('data/orders_raw.csv')").fetchone()[0])
print("all_varchar:", [(r[0],
    r[1]) for r in con.execute(
    "DESCRIBE SELECT * FROM read_csv('data/orders_raw.csv', all_varchar=true)").fetchall()])
print("rows read with all_varchar:",
    con.execute("SELECT COUNT(*) FROM read_csv('data/orders_raw.csv', all_varchar=true)").fetchone()[0])
print("empty customer_id arrives as:",
    con.execute("SELECT customer_id FROM read_csv('data/orders_raw.csv', all_varchar=true) "
                "WHERE order_id = '1007'").fetchone())
print("TRY_CAST('abc' AS DOUBLE):", con.execute("SELECT TRY_CAST('abc' AS DOUBLE)").fetchone()[0],
    "| TRY_CAST('2026-13-40' AS DATE):", con.execute("SELECT TRY_CAST('2026-13-40' AS DATE)").fetchone()[0])
try:
    con.execute("SELECT CAST('abc' AS DOUBLE)")
except duckdb.Error as e:
    print("CAST('abc' AS DOUBLE) raises:", type(e).__name__, "|", str(e).splitlines()[0])
