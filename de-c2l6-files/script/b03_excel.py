"""Excel: الناس بتفتحه، بس هو مش صيغة تخزين."""
import time
import pandas as pd
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
df = pd.read_csv(DATA / "orders.csv", dtype={"store_code": str}, parse_dates=["created_at"])

t = time.perf_counter()
df.to_excel(DATA / "orders.xlsx", index=False, sheet_name="orders")
print("to_excel_seconds:", round(time.perf_counter() - t, 3))
print("xlsx_bytes:", (DATA / "orders.xlsx").stat().st_size)
print("csv_bytes:", (DATA / "orders.csv").stat().st_size)

t = time.perf_counter()
back = pd.read_excel(DATA / "orders.xlsx", sheet_name="orders")
print("read_excel_seconds:", round(time.perf_counter() - t, 3))
print("shape:", back.shape)
print("store_code_dtype:", back["store_code"].dtype)
print("store_code_first3:", back["store_code"].head(3).tolist())
print("created_at_dtype:", back["created_at"].dtype)
print("excel_row_limit_2_pow_20:", 2 ** 20)
