from common import versions
versions()

import pandas as pd

total = 0
parts = []
for i, chunk in enumerate(pd.read_csv("data/big_orders.csv", chunksize=50000), 1):
    parts.append(len(chunk))
    total += len(chunk)
    print("chunk %d rows %d" % (i, len(chunk)))
print("chunks", len(parts), "rows total", total)
chunked_rev = 0.0
for chunk in pd.read_csv("data/big_orders.csv", chunksize=50000):
    chunked_rev += float((chunk["qty"] * chunk["price"]).sum())
full = pd.read_csv("data/big_orders.csv")
full_rev = float((full["qty"] * full["price"]).sum())
print("revenue chunked %.2f" % chunked_rev)
print("revenue full %.2f" % full_rev)
print("same", abs(chunked_rev - full_rev) < 0.005)
