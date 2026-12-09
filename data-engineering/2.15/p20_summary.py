from common import versions
versions()

import json
import pandas as pd

SPEC = {"order_id": "int64", "city": "category", "qty": "int16",
        "price": "float64", "status": "category"}
df = pd.read_csv("data/big_orders.csv", usecols=list(SPEC), dtype=SPEC)
plain = pd.read_csv("data/big_orders.csv", usecols=list(SPEC))
print("spec bytes", int(df.memory_usage(deep=True).sum()))
print("plain bytes", int(plain.memory_usage(deep=True).sum()))
print("saving %.2f" % (plain.memory_usage(deep=True).sum() / df.memory_usage(deep=True).sum()))
print("spec kb", int(df.memory_usage(deep=True).sum() / 1024),
      "plain kb", int(plain.memory_usage(deep=True).sum() / 1024))
print("saving round", int(round(plain.memory_usage(deep=True).sum() / df.memory_usage(deep=True).sum())))
rev_spec = float((df["qty"].astype("float64") * df["price"]).sum())
rev_plain = float((plain["qty"] * plain["price"]).sum())
print("revenue spec %.2f" % rev_spec)
print("revenue plain %.2f" % rev_plain)
print("same revenue", abs(rev_spec - rev_plain) < 0.01)
with open("run/dtype_spec.json", "w") as f:
    json.dump(SPEC, f, indent=2)
    f.write("\n")
print("spec written", sorted(SPEC))
print("rows", len(df))

import os
print("file mb round", int(round(os.path.getsize("data/big_orders.csv") / 1024 / 1024)))
print("cols", len(df.columns))
