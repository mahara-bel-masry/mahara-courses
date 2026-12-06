"""pandas: نفس الملف، بس بجدول وأنواع محسوبة."""
import pandas as pd
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
print("pandas_version:", pd.__version__)

plain = pd.read_csv(DATA / "orders.csv")
print("default_shape:", plain.shape)
print("default_store_code_dtype:", plain["store_code"].dtype)
print("default_store_code_first3:", plain["store_code"].head(3).tolist())
print("default_created_at_dtype:", plain["created_at"].dtype)

df = pd.read_csv(DATA / "orders.csv", dtype={"store_code": str}, parse_dates=["created_at"])
print("typed_shape:", df.shape)
print("typed_dtypes:")
print(df.dtypes.to_string())
print("typed_store_code_first3:", df["store_code"].head(3).tolist())
print("typed_created_at_first:", df["created_at"].iloc[0])
print("typed_qty_mean:", round(float(df["qty"].mean()), 3))
print("typed_price_sum:", round(float(df["price"].sum()), 2))
