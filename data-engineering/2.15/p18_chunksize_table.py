from common import versions
versions()

import tracemalloc
import pandas as pd

for size in (50000, 20000, 5000):
    tracemalloc.start()
    n = 0
    for chunk in pd.read_csv("data/big_orders.csv", chunksize=size):
        n += len(chunk)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    print("chunksize %-6d chunks %d  peak mb %.2f  peak round %d  rows %d" % (
        size, (n + size - 1) // size, peak / 1024 / 1024, int(round(peak / 1024 / 1024)), n))

print("sizes tested", 3)
