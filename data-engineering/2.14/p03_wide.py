from common import versions

versions()

import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
wide = df.pivot_table(index="city", columns="status", values="order_id",
                      aggfunc="count", fill_value=0)
print(wide)
print("wide shape", wide.shape, "cells", wide.size)
print("columns", list(wide.columns))
print("total", int(wide.values.sum()))
