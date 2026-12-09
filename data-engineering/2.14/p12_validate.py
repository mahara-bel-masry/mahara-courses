from common import versions

versions()

import pandas as pd
import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
dup = pd.read_csv("data/lookup_cities_dup.csv", dtype=str, keep_default_na=False)
for how in ("one_to_one", "many_to_one"):
    try:
        df.merge(dup, on="city", how="left", validate=how)
        print(how, "passed")
    except Exception as exc:
        print(how, "->", type(exc).__name__)
        print("   ", str(exc).split("\n")[0])
