import pandas as pd
import clean_lib
from common import versions

versions()
df = clean_lib.clean(clean_lib.load("data/orders.csv"))
cities = pd.read_csv("data/lookup_cities.csv", dtype=str, keep_default_na=False)
m = df.merge(cities, on="city", how="left", validate="many_to_one")
rep = m.pivot_table(index="region", columns="status", values="order_id",
                    aggfunc="count", fill_value=0)
print(rep)
print("regions", len(rep), "cells", rep.size, "total", int(rep.values.sum()))
money = m.pivot_table(index="region", values="revenue", aggfunc="sum")
print(money.round(2).to_string())
print("revenue total %.2f" % m["revenue"].sum())
long = rep.reset_index().melt(id_vars="region", var_name="status", value_name="orders")
print(long.head(3).to_string(index=False))
print("long rows", len(long), "sum", int(long["orders"].sum()))
