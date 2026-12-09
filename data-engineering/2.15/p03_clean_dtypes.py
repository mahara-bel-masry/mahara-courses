from common import versions
versions()

import pandas as pd
import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
print("clean rows", len(df))
for name, t in df.dtypes.items():
    print("  %-9s %s" % (name, t))
before = int(df.memory_usage(deep=True).sum())
small = df.copy()
small["city"] = small["city"].astype("category")
small["status"] = small["status"].astype("category")
after = int(small.memory_usage(deep=True).sum())
print("deep bytes before", before)
print("deep bytes after", after)
print("after over before %.2f" % (after / before))
print("city bytes object", int(df["city"].memory_usage(deep=True)))
print("city bytes category", int(small["city"].memory_usage(deep=True)))
print("status bytes object", int(df["status"].memory_usage(deep=True)))
print("status bytes category", int(small["status"].memory_usage(deep=True)))
print("revenue sum %.2f" % df["revenue"].sum(), "after change %.2f" % small["revenue"].sum())
print("cities", int(df["city"].nunique()), "statuses", int(df["status"].nunique()))
