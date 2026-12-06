"""pandas بتكتب نفس الـCSV، والفرق في الحجم صفر تقريبًا."""
import csv
import time
import pandas as pd
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
df = pd.read_csv(DATA / "orders.csv", dtype={"store_code": str})

t = time.perf_counter()
out = df.to_csv(DATA / "pandas_out.csv", index=False)
print("to_csv_seconds:", round(time.perf_counter() - t, 3))
print("pandas_csv_bytes:", (DATA / "pandas_out.csv").stat().st_size)
print("stdlib_csv_bytes:", (DATA / "orders.csv").stat().st_size)

t = time.perf_counter()
df.to_json(DATA / "pandas_out.json", orient="records", force_ascii=False)
print("to_json_seconds:", round(time.perf_counter() - t, 3))
print("pandas_json_bytes:", (DATA / "pandas_out.json").stat().st_size)

with open(DATA / "orders.csv", encoding="utf-8", newline="") as f:
    stdlib_rows = sum(1 for _ in csv.reader(f)) - 1
print("stdlib_rows:", stdlib_rows, "| pandas_rows:", len(df))
