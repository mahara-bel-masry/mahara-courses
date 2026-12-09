import clean_lib
from common import versions

versions()
df = clean_lib.clean(clean_lib.load("data/orders.csv"))
wide = df.pivot_table(index="city", columns="status", values="order_id",
                      aggfunc="count", fill_value=0)
long = wide.reset_index().melt(id_vars="city", var_name="status", value_name="orders")
by_status = long.groupby("status")["orders"].sum().sort_values(ascending=False)
by_city = long.groupby("city")["orders"].sum().sort_values(ascending=False)
print(by_status.to_string())
print("status total", int(by_status.sum()))
print(by_city.to_string())
print("city total", int(by_city.sum()))
print("top cell")
print(long.sort_values("orders", ascending=False).head(3).to_string(index=False))
