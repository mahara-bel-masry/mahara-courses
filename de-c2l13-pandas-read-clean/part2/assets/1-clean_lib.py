"""The cleaning rule of this lesson, in one place so the tests can import it."""
import pandas as pd

def load(path="data/orders.csv"):
    return pd.read_csv(path, dtype=str, keep_default_na=False)

def audit(df):
    qty = pd.to_numeric(df["qty"], errors="coerce")
    price_raw = pd.to_numeric(df["price"], errors="coerce")
    return {
        "rows": len(df),
        "empty_city": int((df["city"] == "").sum()),
        "qty_word": int(qty.isna().sum()),
        "qty_negative": int((qty < 0).sum()),
        "price_comma": int(price_raw.isna().sum()),
        "status_case": int((df["status"].str.lower() != df["status"]).sum()),
    }

def clean(df):
    qty = pd.to_numeric(df["qty"], errors="coerce")
    price = pd.to_numeric(df["price"].str.replace(",", "", regex=False), errors="coerce")
    keep = (df["city"] != "") & qty.notna() & (qty > 0) & price.notna()
    out = pd.DataFrame({
        "order_id": df.loc[keep, "order_id"].astype(int),
        "city": df.loc[keep, "city"].str.lower().str.strip(),
        "qty": qty[keep].astype(int),
        "price": price[keep],
        "status": df.loc[keep, "status"].str.lower().str.strip(),
    })
    out["revenue"] = out["qty"] * out["price"]
    return out.reset_index(drop=True)
