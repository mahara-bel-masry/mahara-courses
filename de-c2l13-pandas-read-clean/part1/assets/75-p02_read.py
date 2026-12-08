"""Step 3 and 4: read the file and look at what pandas actually stored."""
import pandas as pd
from common import versions

def main():
    versions()
    df = pd.read_csv("data/orders.csv", dtype=str, keep_default_na=False)
    print("shape", df.shape)
    print("columns", ", ".join(df.columns))
    print("head 3:")
    print(df.head(3).to_string(index=False))
    print("dtypes:")
    print(df.dtypes.to_string())
    print("all object", bool((df.dtypes.astype(str) == "object").all()))
    print("memory deep bytes", int(df.memory_usage(deep=True).sum()))
    print("memory deep KiB", int(df.memory_usage(deep=True).sum()) // 1024)
    comma = df[df["price"].str.contains(",")]
    print("prices with a comma", len(comma))
    print("examples", comma["price"].iloc[0], comma["price"].iloc[1])
    print("city empty string", int((df["city"] == "").sum()))
    print("city NaN", int(df["city"].isna().sum()))
    print("qty not a number rows", int(pd.to_numeric(df["qty"], errors="coerce").isna().sum()))

main()
