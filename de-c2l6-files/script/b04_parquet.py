"""Parquet: عمودي، مضغوط، وبيحفظ الأنواع."""
import time
import pandas as pd
import pyarrow.parquet as pq
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
df = pd.read_csv(DATA / "orders.csv", dtype={"store_code": str}, parse_dates=["created_at"])

t = time.perf_counter()
df.to_parquet(DATA / "orders.parquet", index=False, compression="snappy")
print("to_parquet_seconds:", round(time.perf_counter() - t, 3))
print("parquet_bytes:", (DATA / "orders.parquet").stat().st_size)
print("csv_bytes:", (DATA / "orders.csv").stat().st_size)

t = time.perf_counter()
back = pd.read_parquet(DATA / "orders.parquet")
print("read_parquet_seconds:", round(time.perf_counter() - t, 3))
print("shape:", back.shape)
print("dtypes:")
print(back.dtypes.to_string())
print("store_code_first3:", back["store_code"].head(3).tolist())
print("schema:")
print(pq.read_schema(DATA / "orders.parquet"))
