from common import versions
versions()

import pandas as pd

raw = pd.read_csv("data/orders.csv", dtype=str, keep_default_na=False)
qty = pd.to_numeric(raw["qty"], errors="coerce")
print("to_numeric dtype", qty.dtype, "missing", int(qty.isna().sum()))
try:
    hard = qty.astype("int64")
    print("astype int64 ok", hard.dtype)
except Exception as e:
    print("astype int64 failed:", type(e).__name__, str(e)[:90])
safe = qty.astype("Int64")
print("Int64 dtype", safe.dtype, "missing", int(safe.isna().sum()))
print("Int64 bytes", int(safe.memory_usage(deep=True)), "float64 bytes", int(qty.memory_usage(deep=True)))
print("Int64 head", [str(v) for v in safe.head(6)])
print("sum ignoring missing", int(safe.sum()))
print("float sum", float(qty.sum()))

print("int64 minus float64 bytes", int(safe.memory_usage(deep=True) - qty.memory_usage(deep=True)))
