from common import versions
versions()

import pandas as pd

df = pd.read_csv("data/orders.csv")
print("rows", len(df), "cols", len(df.columns))
for name, t in df.dtypes.items():
    print("  %-9s %s" % (name, t))
mem = df.memory_usage(deep=True)
for name, b in mem.items():
    print("  %-9s %d bytes" % (name, int(b)))
print("total deep bytes", int(mem.sum()))
print("qty sample values", [str(v) for v in df["qty"].head(6)])
print("price sample values", [str(v) for v in df["price"].head(6)])

print("order id bytes per row", int(mem["order_id"] / len(df)))
print("city bytes per row", int(mem["city"] / len(df)))
print("qty bytes per row", int(mem["qty"] / len(df)))
print("total bytes per row", int(mem.sum() / len(df)))

import clean_lib
aud = clean_lib.audit(clean_lib.load("data/orders.csv"))
print("audit empty city", aud["empty_city"])
print("audit qty word", aud["qty_word"])
print("audit qty negative", aud["qty_negative"])
print("audit price comma", aud["price_comma"])
print("audit status case", aud["status_case"])
print("audit rows", aud["rows"])

lens = sorted({len(v) for v in df["city"] if isinstance(v, str) and v})
print("city value lengths", lens)

import os
print("file bytes", os.path.getsize("data/orders.csv"))
