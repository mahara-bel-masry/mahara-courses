from common import versions

versions()

import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
wide = df.pivot_table(index="city", columns="status", values="order_id",
                      aggfunc="count", fill_value=0)
long = wide.reset_index().melt(id_vars="city", var_name="status", value_name="orders")
back = long.pivot(index="city", columns="status", values="orders")
print("back shape", back.shape)
print("identical", back.equals(wide))
print(back)
