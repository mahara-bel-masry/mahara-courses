from common import versions

versions()

import pandas as pd
import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
dup = pd.read_csv("data/lookup_cities_dup.csv", dtype=str, keep_default_na=False)
print("lookup rows", len(dup), "unique cities", dup["city"].nunique())
merged = df.merge(dup, on="city", how="left")
print("orders", len(df), "merged", len(merged), "extra", len(merged) - len(df))
print("tanta orders", int((df["city"] == "tanta").sum()))
print("revenue before %.2f after %.2f" % (df["revenue"].sum(), merged["revenue"].sum()))
