from common import versions

versions()

import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
wide = df.pivot_table(index="city", columns="status", values="order_id",
                      aggfunc="count", fill_value=0)
long = wide.reset_index().melt(id_vars="city", var_name="status", value_name="orders")
print(long.head(6).to_string(index=False))
print("long rows", len(long), "wide cells", wide.size)
print("sum long", int(long["orders"].sum()), "sum wide", int(wide.values.sum()))
print("columns", list(long.columns))
