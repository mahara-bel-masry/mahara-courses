"""الخط كامل: اقرا الملف الوسخ، نظّف، واكتب الناتج بصيغتين مع القياس."""
import time
import pandas as pd
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"

t = time.perf_counter()
df = pd.read_csv(DATA / "orders_dirty.csv", dtype={"store_code": str}, na_values=["N/A", "", "abc"])
df["created_at"] = pd.to_datetime(df["created_at"], errors="coerce", format="%Y-%m-%d %H:%M:%S")
read_s = time.perf_counter() - t
total = len(df)

clean = df.dropna()
clean = clean[(clean["qty"] > 0) & (clean["price"] > 0)]
kept = len(clean)
revenue = round(float((clean["qty"] * clean["price"]).sum()), 2)
print("read_seconds:", round(read_s, 3))
print("rows_total:", total, "| rows_kept:", kept, "| rows_rejected:", total - kept)
print("revenue:", revenue)

ref = pd.read_csv(DATA / "orders.csv")
ref_revenue = round(float((ref["qty"] * ref["price"]).sum()), 2)
print("revenue_from_clean_file:", ref_revenue, "| same:", abs(ref_revenue - revenue) < 0.01)

t = time.perf_counter()
clean.to_parquet(DATA / "clean.parquet", index=False, compression="snappy")
pq_s = time.perf_counter() - t
t = time.perf_counter()
clean.to_csv(DATA / "clean.csv", index=False)
csv_s = time.perf_counter() - t
print("clean_parquet_bytes:", (DATA / "clean.parquet").stat().st_size, "write_s:", round(pq_s, 3))
print("clean_csv_bytes:", (DATA / "clean.csv").stat().st_size, "write_s:", round(csv_s, 3))
print("parquet_dtypes:")
print(pd.read_parquet(DATA / "clean.parquet").dtypes.to_string())
