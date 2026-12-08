"""Two ways to read the same file, and what each one puts in memory."""
import pandas as pd
from common import versions

def main():
    versions()
    guessed = pd.read_csv("data/orders.csv")
    print("guessed dtypes:")
    print(guessed.dtypes.to_string())
    print("guessed non-object columns", int((guessed.dtypes.astype(str) != "object").sum()))
    print("guessed memory deep bytes", int(guessed.memory_usage(deep=True).sum()))
    explicit = pd.read_csv("data/orders.csv", dtype=str, keep_default_na=False)
    print("explicit dtypes all object", bool((explicit.dtypes.astype(str) == "object").all()))
    print("explicit memory deep bytes", int(explicit.memory_usage(deep=True).sum()))
    print("order_id dtype guessed", str(guessed["order_id"].dtype),
          "| explicit", str(explicit["order_id"].dtype))
    print("qty dtype guessed", str(guessed["qty"].dtype),
          "| explicit", str(explicit["qty"].dtype))
    print("city NaN guessed", int(guessed["city"].isna().sum()),
          "| explicit", int(explicit["city"].isna().sum()))
    print("city empty guessed", int((guessed["city"] == "").sum()),
          "| explicit", int((explicit["city"] == "").sum()))
    print("guessed qty sum with the word in it:", guessed["qty"].sum()[:40])

main()
