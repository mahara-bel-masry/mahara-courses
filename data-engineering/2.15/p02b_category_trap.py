from common import versions
versions()

import pandas as pd

df = pd.read_csv("data/orders.csv", dtype=str, keep_default_na=False)
cat = df["city"].astype("category")
obj = df["city"]
print("cat vs cat same values", bool((cat == cat).all()))
print("cat vs object same values", bool((cat == obj).all()))
new = pd.Series(["cairo", "giza"], dtype="category")
try:
    print("cat vs new cat", bool((cat.head(2) == new).all()))
except Exception as e:
    print("cat vs new cat failed:", type(e).__name__, str(e)[:80])
mixed = pd.concat([cat.head(2), new], ignore_index=True)
print("concat of two categories -> dtype", mixed.dtype)
print("concat deep bytes", int(mixed.memory_usage(deep=True)))
again = mixed.astype("category")
print("after astype category dtype", again.dtype, "bytes", int(again.memory_usage(deep=True)))
print("categories now", list(again.cat.categories))
print("groupby index order", [str(k) for k in cat.groupby(cat, observed=True).size().index])
print("sort values head", [str(v) for v in cat.sort_values().head(3)])
print("value_counts head", [str(k) for k in cat.value_counts().head(3).index])
