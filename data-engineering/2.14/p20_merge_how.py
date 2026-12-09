import pandas as pd
import clean_lib
from common import versions

versions()
df = clean_lib.clean(clean_lib.load("data/orders.csv"))
partial = pd.read_csv("data/lookup_cities_partial.csv", dtype=str, keep_default_na=False)
print("lookup rows", len(partial), "cities", partial["city"].nunique())
for how in ("inner", "left", "right", "outer"):
    m = df.merge(partial, on="city", how=how)
    print(how, "rows", len(m), "revenue %.2f" % m["revenue"].sum(),
          "missing", int(m["region"].isna().sum()))
print("orders total", len(df), "revenue %.2f" % df["revenue"].sum())
print("tanta orders", int((df["city"] == "tanta").sum()))
