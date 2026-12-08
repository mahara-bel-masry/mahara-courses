"""Step 6 and 7: what is missing, what a mask counts, and what dropna misses."""
import pandas as pd
from common import versions

def main():
    versions()
    df = pd.read_csv("data/orders.csv", dtype=str, keep_default_na=False)
    print("NaN per column:")
    print(df.isna().sum().to_string())
    print("city empty string", int((df["city"] == "").sum()),
          "| city NaN", int(df["city"].isna().sum()))
    qty_num = pd.to_numeric(df["qty"], errors="coerce")
    print("city not empty", int((df["city"] != "").sum()))
    print("qty is a number", int(qty_num.notna().sum()))
    print("city not empty and qty is a number", int(((df["city"] != "") & qty_num.notna()).sum()))
    print("rejected by those two rules", int(len(df) - ((df["city"] != "") & qty_num.notna()).sum()))
    print("dropna on city keeps", len(df.dropna(subset=["city"])),
          "| drops", len(df) - len(df.dropna(subset=["city"])))
    both = df.assign(qty_num=qty_num).dropna(subset=["city", "qty_num"])
    print("dropna on city and qty_num keeps", len(both), "| drops", len(df) - len(both))
    print("empty city rows that dropna left behind", int((df["city"] == "").sum()))
    fixed = df.assign(city=df["city"].replace("", "unknown"))
    print("after replacing empty with unknown, empty city rows",
          int((fixed["city"] == "").sum()))

main()
