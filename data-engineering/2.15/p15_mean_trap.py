from common import versions
versions()

import pandas as pd

means = []
sizes = []
for chunk in pd.read_csv("data/big_orders.csv", chunksize=30000):
    means.append(float(chunk["price"].mean()))
    sizes.append(len(chunk))
naive = sum(means) / len(means)
weighted = sum(m * n for m, n in zip(means, sizes)) / sum(sizes)
full = float(pd.read_csv("data/big_orders.csv")["price"].mean())
print("chunk sizes", sizes)
print("per chunk means", ["%.4f" % m for m in means])
print("average of means %.6f" % naive)
print("weighted mean %.6f" % weighted)
print("true mean %.6f" % full)
print("naive error %.6f" % abs(naive - full))
print("weighted error %.6f" % abs(weighted - full))
print("naive error cents %.2f" % (abs(naive - full) * 100))
print("naive 2dp %.2f  weighted 2dp %.2f  true 2dp %.2f" % (naive, weighted, full))

print("chunk size", 30000, "full chunks", len([s for s in sizes if s == 30000]))
