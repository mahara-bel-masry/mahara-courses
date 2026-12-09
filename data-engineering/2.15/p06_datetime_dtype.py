from common import versions
versions()

import pandas as pd

df = pd.read_csv("data/big_orders.csv", usecols=["order_id", "order_date"])
print("rows", len(df))
print("raw dtype", df["order_date"].dtype)
print("raw bytes", int(df["order_date"].memory_usage(deep=True)))
dt = pd.to_datetime(df["order_date"], format="%Y-%m-%d")
print("datetime dtype", dt.dtype)
print("datetime bytes", int(dt.memory_usage(deep=True)))
print("bytes ratio %.2f" % (df["order_date"].memory_usage(deep=True) / dt.memory_usage(deep=True)))
print("raw mb round", int(round(df["order_date"].memory_usage(deep=True) / 1024 / 1024)),
      "datetime mb round", int(round(dt.memory_usage(deep=True) / 1024 / 1024)))
print("ratio round", int(round(df["order_date"].memory_usage(deep=True) / dt.memory_usage(deep=True))))
print("first date", str(dt.iloc[0]), "last date", str(dt.iloc[-1]))
print("month counts", {int(k): int(v) for k, v in dt.dt.month.value_counts().sort_index().items()})
print("year counts", {int(k): int(v) for k, v in dt.dt.year.value_counts().sort_index().items()})
try:
    df["order_date"].dt.month
    print("object .dt worked")
except Exception as e:
    print("object .dt failed:", type(e).__name__, str(e)[:80])

print("date string length", len(df["order_date"].iloc[0]))
