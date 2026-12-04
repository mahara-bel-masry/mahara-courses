# Lesson 1.5: what the plan says about reading Parquet. EXPLAIN only: nothing here is timed.
import duckdb
from common import versions
versions()
con = duckdb.connect()
F = "run/files/orders_groups.parquet"
def plan(title, sql):
    print("==", title)
    for row in con.execute("EXPLAIN " + sql).fetchall(): print(row[1])
plan("one column", f"SELECT SUM(qty) FROM '{F}'")
plan("a filter on order_id", f"SELECT COUNT(*) FROM '{F}' WHERE order_id BETWEEN 120000 AND 150000")
print("== row groups whose min and max overlap 120000 to 150000")
q = (f"SELECT row_group_id, stats_min_value, stats_max_value FROM parquet_metadata('{F}') "
     "WHERE path_in_schema = 'order_id' AND CAST(stats_min_value AS BIGINT) <= 150000 "
     "AND CAST(stats_max_value AS BIGINT) >= 120000")
print(con.execute(q).fetchall())
n = con.execute(f"SELECT COUNT(*) FROM '{F}' WHERE order_id BETWEEN 120000 AND 150000").fetchone()[0]
print("rows counted:", n)
