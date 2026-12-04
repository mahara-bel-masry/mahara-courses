# Lesson 1.5: a local folder in zones, Parquet partitioned by month. A real local folder, not a cloud one.
import duckdb, os, shutil
from common import versions
versions()
shutil.rmtree("run/lake", ignore_errors=True)
os.makedirs("run/lake/raw"); shutil.copy("run/files/orders.csv", "run/lake/raw/orders_2026.csv")
con = duckdb.connect()
con.execute("COPY (SELECT *, month(order_date) AS month FROM read_csv('run/lake/raw/orders_2026.csv')) "
            "TO 'run/lake/clean' (FORMAT parquet, COMPRESSION zstd, PARTITION_BY (month))")
ALL = "read_parquet('run/lake/clean/*/*.parquet', hive_partitioning=true)"
con.execute(f"COPY (SELECT product_id, SUM(qty*unit_price) AS revenue FROM {ALL} GROUP BY 1 ORDER BY 1) "
            "TO 'run/lake/served_products.csv' (HEADER, DELIMITER ',')")
print("zones:", sorted(os.listdir("run/lake")))
parts = sorted(os.listdir("run/lake/clean"))
print("partition folders:", len(parts), "| first three:", parts[:3])
print("files in the first folder:", os.listdir("run/lake/clean/" + parts[0]))
print("rows read back from all partitions:", con.execute(f"SELECT COUNT(*) FROM {ALL}").fetchone()[0])
print("rows in month 3 only:", con.execute(f"SELECT COUNT(*) FROM {ALL} WHERE month = 3").fetchone()[0])
print("served_products.csv:", open("run/lake/served_products.csv").read().split())
