from common import versions
versions()

import pandas as pd

df = pd.read_csv("data/orders.csv", dtype=str, keep_default_na=False)
obj = df["city"]
cat = obj.astype("category")
print("city unique", int(obj.nunique()), "of", len(obj), "rows")
print("object bytes", int(obj.memory_usage(deep=True)))
print("category bytes", int(cat.memory_usage(deep=True)))
print("saving %.1f times" % (obj.memory_usage(deep=True) / cat.memory_usage(deep=True)))
print("object dtype", obj.dtype, "| category dtype", cat.dtype)
print("categories", list(cat.cat.categories))
print("cat codes head", [int(v) for v in cat.cat.codes.head(8)])
print("same values", bool((cat.astype(str) == obj).all()))
