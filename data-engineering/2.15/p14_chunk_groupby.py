from common import versions
versions()

import pandas as pd

acc = {}
for chunk in pd.read_csv("data/big_orders.csv", chunksize=50000, dtype={"city": "category"}):
    g = (chunk["qty"] * chunk["price"]).groupby(chunk["city"], observed=True).sum()
    for city, v in g.items():
        acc[city] = acc.get(city, 0.0) + float(v)
full = pd.read_csv("data/big_orders.csv", dtype={"city": "category"})
true = (full["qty"] * full["price"]).groupby(full["city"], observed=True).sum()
for city in sorted(acc):
    print("%-6s chunked %.2f  full %.2f  diff %.6f" % (city, acc[city], float(true[city]),
          abs(acc[city] - float(true[city]))))
print("grand total chunked %.2f" % sum(acc.values()))
print("grand total full %.2f" % float(true.sum()))
print("all close", all(abs(acc[c] - float(true[c])) < 0.01 for c in acc))

print("cities", len(acc))
