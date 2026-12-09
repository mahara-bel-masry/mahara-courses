from common import versions

versions()

import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
big = df[df["price"] > 1000]
print("orders over 1000", len(big), "revenue %.2f" % big["revenue"].sum())
w_nan = big.pivot_table(index="city", columns="status", values="order_id", aggfunc="count")
w_zero = big.pivot_table(index="city", columns="status", values="order_id",
                         aggfunc="count", fill_value=0)
print("NaN cells", int(w_nan.isna().sum().sum()), "zero cells", int((w_zero == 0).sum().sum()))
print(w_nan.to_string())
print("stacked from NaN", len(w_nan.stack()), "stacked from zero", len(w_zero.stack()))
print("sum NaN version %.0f zero version %.0f" % (w_nan.stack().sum(), w_zero.stack().sum()))
