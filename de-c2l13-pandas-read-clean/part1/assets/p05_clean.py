"""Step 8: the cleaning run, with a counter for every rule."""
import pandas as pd
from common import versions, money
from clean_lib import load, audit, clean

def main():
    versions()
    df = load()
    a = audit(df)
    for k in ("rows", "empty_city", "qty_word", "qty_negative", "price_comma", "status_case"):
        print("%-13s %d" % (k, a[k]))
    dropped = a["empty_city"] + a["qty_word"] + a["qty_negative"]
    repaired = a["price_comma"] + a["status_case"]
    print("dropped", dropped)
    print("repaired", repaired)
    out = clean(df)
    print("kept", len(out))
    print("kept == rows - dropped", len(out) == a["rows"] - dropped)
    print("NaN left in the result", int(out.isna().sum().sum()))
    print("dtypes:")
    print(out.dtypes.to_string())
    print("money", money(out["revenue"].sum()))
    print("first 3 cleaned rows:")
    print(out.head(3).to_string(index=False))

main()
