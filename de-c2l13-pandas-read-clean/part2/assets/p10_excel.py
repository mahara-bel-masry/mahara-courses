"""Step 14: out to Excel and back, and what survives the trip."""
import pandas as pd
from common import versions, money
from clean_lib import load, clean

def main():
    versions()
    df = clean(load())
    df.to_excel("run/orders_clean.xlsx", index=False, sheet_name="orders")
    back = pd.read_excel("run/orders_clean.xlsx", sheet_name="orders")
    print("written", len(df), "| read back", len(back))
    print("same money", money(df["revenue"].sum()) == money(back["revenue"].sum()),
          money(back["revenue"].sum()))
    print("same columns", list(df.columns) == list(back.columns))
    print("dtypes after the trip:")
    print(back.dtypes.to_string())
    print("order_id dtype in pandas", str(df["order_id"].dtype),
          "| after Excel", str(back["order_id"].dtype))
    print("price dtype in pandas", str(df["price"].dtype),
          "| after Excel", str(back["price"].dtype))
    print("first row back", int(back["order_id"].iloc[0]), "%.2f" % back["price"].iloc[0])

main()
