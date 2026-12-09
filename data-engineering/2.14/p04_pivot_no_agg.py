from common import versions

versions()

import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
try:
    df.pivot(index="city", columns="status", values="qty")
except ValueError as exc:
    print("ValueError:", exc)
print("pivot without aggfunc refuses when a cell has more than one row")
