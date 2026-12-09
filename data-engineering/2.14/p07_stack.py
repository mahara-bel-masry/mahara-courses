from common import versions

versions()

import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
wide = df.pivot_table(index="city", columns="status", values="order_id",
                      aggfunc="count", fill_value=0)
stacked = wide.stack()
print("stacked entries", len(stacked), "wide cells", wide.size)
print("index names", stacked.index.names)
print(stacked.head(5).to_string())
print("sum", int(stacked.sum()))
print("type", type(stacked).__name__)
