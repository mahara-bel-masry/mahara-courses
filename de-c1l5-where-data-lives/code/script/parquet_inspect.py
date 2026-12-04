# Lesson 1.5: look inside a Parquet file with DuckDB: schema, row groups, compression, column chunk sizes.
import duckdb
from common import versions
versions()
con = duckdb.connect()
con.execute("COPY (SELECT * FROM 'run/files/orders_zstd.parquet') TO 'run/files/orders_groups.parquet' "
            "(FORMAT parquet, COMPRESSION zstd, ROW_GROUP_SIZE 50000)")
f = "run/files/orders_groups.parquet"
print("schema:", [(r[0], r[1]) for r in con.execute(f"DESCRIBE SELECT * FROM '{f}'").fetchall()])
print("row groups (id, rows):", con.execute(
    f"SELECT row_group_id, MAX(row_group_num_rows) FROM parquet_metadata('{f}') GROUP BY 1 ORDER BY 1").fetchall())
print("compression used:", con.execute(f"SELECT DISTINCT compression FROM parquet_metadata('{f}')").fetchall())
print("column chunk sizes in row group 0 (name, compressed, uncompressed):")
for r in con.execute(f"SELECT path_in_schema, total_compressed_size, total_uncompressed_size "
                     f"FROM parquet_metadata('{f}') WHERE row_group_id = 0 ORDER BY 1").fetchall(): print(" ", r)
print("min and max of order_id per row group:", con.execute(
    f"SELECT row_group_id, stats_min, stats_max FROM parquet_metadata('{f}') "
    f"WHERE path_in_schema = 'order_id' ORDER BY 1").fetchall())
