"""Step 5: to_numeric on a column that only looks numeric."""
import pandas as pd
from common import versions

def main():
    versions()
    df = pd.read_csv("data/orders.csv", dtype=str, keep_default_na=False)
    price_raw = pd.to_numeric(df["price"], errors="coerce")
    print("price NaN with the comma left in", int(price_raw.isna().sum()))
    price_fixed = pd.to_numeric(df["price"].str.replace(",", "", regex=False), errors="coerce")
    print("price NaN after removing the comma", int(price_fixed.isna().sum()))
    print("sample", df["price"].iloc[0], "->", "%.2f" % price_fixed.iloc[0])
    qty_num = pd.to_numeric(df["qty"], errors="coerce")
    print("qty NaN (a word where a number belongs)", int(qty_num.isna().sum()))
    print("qty negative", int((qty_num < 0).sum()))
    print("qty positive", int((qty_num > 0).sum()))
    print("qty min", int(qty_num.min()), "qty max", int(qty_num.max()))

main()
