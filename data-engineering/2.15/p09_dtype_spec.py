from common import versions
versions()

import pandas as pd

SPEC = {"order_id": "int64", "city": "category", "qty": "int16",
        "price": "float64", "status": "category"}
a = pd.read_csv("data/big_orders.csv", usecols=list(SPEC))
print("rows", len(a), "cols", len(a.columns))
for name, t in a.dtypes.items():
    print("  %-9s %s" % (name, t))
b = pd.read_csv("data/big_orders.csv", usecols=list(SPEC), dtype=SPEC)
print("spec dtypes", {k: str(v) for k, v in b.dtypes.items()})
print("inferred deep bytes", int(a.memory_usage(deep=True).sum()))
print("spec deep bytes", int(b.memory_usage(deep=True).sum()))
print("ratio %.2f" % (a.memory_usage(deep=True).sum() / b.memory_usage(deep=True).sum()))
print("inferred kb", int(a.memory_usage(deep=True).sum() / 1024),
      "spec kb", int(b.memory_usage(deep=True).sum() / 1024))
print("ratio round", int(round(a.memory_usage(deep=True).sum() / b.memory_usage(deep=True).sum())))
print("city bytes inferred", int(a["city"].memory_usage(deep=True)))
print("city bytes spec", int(b["city"].memory_usage(deep=True)))
print("qty bytes inferred", int(a["qty"].memory_usage(deep=True)))
print("qty bytes spec", int(b["qty"].memory_usage(deep=True)))
print("city kb inferred", int(a["city"].memory_usage(deep=True) / 1024),
      "city kb spec", int(b["city"].memory_usage(deep=True) / 1024))
print("qty kb inferred", int(a["qty"].memory_usage(deep=True) / 1024),
      "qty kb spec", int(b["qty"].memory_usage(deep=True) / 1024))
print("city counts equal", bool(a["city"].value_counts().sort_index().equals(
      b["city"].astype(str).value_counts().sort_index())))
