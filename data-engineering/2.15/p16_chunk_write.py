from common import versions
versions()

import os
import pandas as pd

out = "/tmp/de215_kept_orders.csv"
if os.path.exists(out):
    os.remove(out)
written = 0
first = True
for chunk in pd.read_csv("data/big_orders.csv", chunksize=50000):
    keep = chunk[chunk["qty"] * chunk["price"] > 1000]
    if len(keep):
        keep.to_csv(out, mode="w" if first else "a", header=first, index=False)
        first = False
        written += len(keep)
    print("chunk kept %d running %d" % (len(keep), written))
print("rows written", written)
print("file lines", sum(1 for _ in open(out)) - 1)
print("file bytes", os.path.getsize(out))
print("file mb round", int(round(os.path.getsize(out) / 1024 / 1024)))
back = pd.read_csv(out)
print("rows read back", len(back))
print("revenue kept %.2f" % float((back["qty"] * back["price"]).sum()))
full = pd.read_csv("data/big_orders.csv")
mask = full["qty"] * full["price"] > 1000
print("revenue full filter %.2f" % float((full.loc[mask, "qty"] * full.loc[mask, "price"]).sum()))
os.remove(out)
print("temp file removed", not os.path.exists(out))

print("revenue filter above", 1000, "chunk size", 50000)
print("chunk rows", 50000)
