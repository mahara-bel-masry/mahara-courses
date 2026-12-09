import sqlite3
import pandas as pd
from common import versions

versions()
raw = pd.read_csv("data/orders.csv", dtype=str, keep_default_na=False)
print("raw rows", len(raw), "columns", len(raw.columns))
con = sqlite3.connect("data/shop.db")
print("db rows", con.execute("select count(*) from orders").fetchone()[0])
con.close()
