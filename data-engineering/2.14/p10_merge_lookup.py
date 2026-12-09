from common import versions

versions()

import pandas as pd
import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
cities = pd.read_csv("data/lookup_cities.csv", dtype=str, keep_default_na=False)
print(cities.to_string(index=False))
merged = df.merge(cities, on="city", how="left", validate="many_to_one")
print("rows before", len(df), "after", len(merged))
print("missing city_ar", int(merged["city_ar"].isna().sum()))
print(merged.head(3)[["order_id", "city", "city_ar", "region"]].to_string(index=False))
print("revenue %.2f" % merged["revenue"].sum())
