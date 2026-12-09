from common import versions

versions()

import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
long = df.melt(id_vars=["order_id", "city"], value_vars=["qty", "price"],
               var_name="measure", value_name="value")
print(long.head(4).to_string(index=False))
print("rows", len(long), "orders", len(df))
print("qty rows", int((long["measure"] == "qty").sum()),
      "price rows", int((long["measure"] == "price").sum()))
print("qty sum %.0f" % long.loc[long["measure"] == "qty", "value"].sum(),
      "df qty sum %.0f" % df["qty"].sum())
print("price sum %.2f" % long.loc[long["measure"] == "price", "value"].sum())
