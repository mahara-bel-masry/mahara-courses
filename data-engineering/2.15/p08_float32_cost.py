from common import versions
versions()

import pandas as pd
import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
rev64 = df["revenue"]
rev32 = rev64.astype("float32")
print("float64 bytes", int(rev64.memory_usage(deep=True)))
print("float32 bytes", int(rev32.memory_usage(deep=True)))
print("sum float64 %.2f" % rev64.sum())
print("sum float32 %.2f" % float(rev32.sum()))
print("difference %.2f" % abs(rev64.sum() - float(rev32.sum())))
print("max abs row error %.6f" % (rev64 - rev32.astype("float64")).abs().max())
p32 = df["price"].astype("float32")
print("price sum float64 %.2f" % df["price"].sum())
print("price sum float32 %.2f" % float(p32.sum()))

print("difference piasters %.0f" % (abs(rev64.sum() - float(rev32.sum())) * 100))
