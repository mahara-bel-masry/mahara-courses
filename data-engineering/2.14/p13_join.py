from common import versions

versions()

import pandas as pd
import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
cities = pd.read_csv("data/lookup_cities.csv", dtype=str,
                     keep_default_na=False).set_index("city")
joined = df.set_index("city").join(cities, how="left")
print("rows", len(joined), "missing region", int(joined["region"].isna().sum()))
print(joined.head(3)[["order_id", "city_ar", "region", "revenue"]].to_string())
print("index name", joined.index.name)
