from common import versions

versions()

import pandas as pd
import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
half = len(df) // 2
both = pd.concat([df.iloc[:half], df.iloc[half:]], ignore_index=True)
print("half rows", half, half, "concat rows", len(both))
print("identical to source", both.equals(df.reset_index(drop=True)))
side = pd.concat([df[["order_id", "revenue"]],
                  df[["qty"]].rename(columns={"qty": "units"})], axis=1)
print("side columns", list(side.columns), "rows", len(side))
print("same index", side.index.equals(df.index))
print("side revenue sum %.2f" % side["revenue"].sum())
