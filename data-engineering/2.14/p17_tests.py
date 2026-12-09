from common import versions

versions()

import pandas as pd
import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
wide = df.pivot_table(index="city", columns="status", values="order_id",
                      aggfunc="count", fill_value=0)
long = wide.reset_index().melt(id_vars="city", var_name="status", value_name="orders")
back = long.pivot(index="city", columns="status", values="orders")
cities = pd.read_csv("data/lookup_cities.csv", dtype=str, keep_default_na=False)
merged = df.merge(cities, on="city", how="left", validate="many_to_one")

tests = [
    ("wide rows", len(wide) == df["city"].nunique()),
    ("wide columns", len(wide.columns) == df["status"].nunique()),
    ("wide total", int(wide.values.sum()) == len(df)),
    ("long rows", len(long) == wide.size),
    ("round trip", back.equals(wide)),
    ("merge keeps rows", len(merged) == len(df)),
]
ok = 0
for name, passed in tests:
    print(("OK  " if passed else "FAIL"), name)
    ok += bool(passed)
print("tests", ok, "of", len(tests))
