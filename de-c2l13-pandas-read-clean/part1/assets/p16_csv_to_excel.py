"""The raw file through Excel and back: what Excel keeps and what it changes."""
import pandas as pd
from common import versions

def main():
    versions()
    raw = pd.read_csv("data/orders.csv", dtype=str, keep_default_na=False)
    raw.to_excel("run/orders_raw.xlsx", index=False, sheet_name="orders")
    back = pd.read_excel("run/orders_raw.xlsx", sheet_name="orders")
    print("rows written", len(raw), "| rows read back", len(back))
    print("dtypes after Excel:")
    print(back.dtypes.to_string())
    print("order_id dtype before Excel", str(raw["order_id"].dtype),
          "| after", str(back["order_id"].dtype))
    print("qty dtype before Excel", str(raw["qty"].dtype), "| after", str(back["qty"].dtype))
    print("price dtype before Excel", str(raw["price"].dtype), "| after", str(back["price"].dtype))
    print("city NaN before", int(raw["city"].isna().sum()), "| after", int(back["city"].isna().sum()))
    print("city empty before", int((raw["city"] == "").sum()),
          "| after", int((back["city"] == "").sum()))
    print("qty word rows before", int((raw["qty"] == "two").sum()),
          "| after", int((back["qty"] == "two").sum()))
    print("first order_id back", back["order_id"].iloc[0], "type", type(back["order_id"].iloc[0]).__name__)

main()
