from common import versions
versions()

import pandas as pd

df = pd.read_csv("data/orders.csv", dtype=str, keep_default_na=False)
q = df["qty"]
print("qty dtype", q.dtype)
print("first five", [str(v) for v in q.head(5)])
try:
    print("mean", float(q.mean()))
except Exception as e:
    print("mean failed:", type(e).__name__, str(e))
num = pd.to_numeric(q, errors="coerce")
print("coerced dtype", num.dtype, "missing", int(num.isna().sum()))
print("mean after coerce %.4f" % num.mean())
print("mean 2dp %.2f" % num.mean())
print("words left in column", int(num.isna().sum()), "of", len(num))
print("dtype of mixed sample", pd.Series(["7", "two", "3"]).dtype)
print("mixed sum", float(pd.Series(["7", "two", "3"]).astype("object").apply(
      lambda v: pd.to_numeric(v, errors="coerce")).sum()))
