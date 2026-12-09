from common import versions
versions()

import pandas as pd

obj = pd.read_csv("data/big_orders.csv", usecols=["city"])["city"]
cat = obj.astype("category")
print("rows", len(obj))
print("object bytes", int(obj.memory_usage(deep=True)))
print("category bytes", int(cat.memory_usage(deep=True)))
print("saving %.1f times" % (obj.memory_usage(deep=True) / cat.memory_usage(deep=True)))
print("object kb", int(obj.memory_usage(deep=True) / 1024), "category kb", int(cat.memory_usage(deep=True) / 1024))
print("saving round", int(round(obj.memory_usage(deep=True) / cat.memory_usage(deep=True))))
print("unique", int(obj.nunique()))
st = pd.read_csv("data/big_orders.csv", usecols=["status"])["status"]
print("status object bytes", int(st.memory_usage(deep=True)))
print("status category bytes", int(st.astype("category").memory_usage(deep=True)))
print("status unique", int(st.nunique()))
print("status object kb", int(st.memory_usage(deep=True) / 1024),
      "status category kb", int(st.astype("category").memory_usage(deep=True) / 1024))
