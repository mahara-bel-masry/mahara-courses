from common import versions

versions()

import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
wide = df.pivot_table(index="city", columns="status", values="order_id",
                      aggfunc="count", fill_value=0)
long = wide.reset_index().melt(id_vars="city", var_name="status", value_name="orders")
w = int(wide.memory_usage(deep=True).sum())
l = int(long.memory_usage(deep=True).sum())
print("wide deep bytes", w, "cells", wide.size)
print("long deep bytes", l, "rows", len(long))
print("long over wide %.2f" % (l / w))
print("wide dtypes", sorted(str(t) for t in wide.dtypes.unique()))
