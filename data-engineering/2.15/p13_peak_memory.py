from common import versions
versions()

import tracemalloc
import pandas as pd

tracemalloc.start()
df = pd.read_csv("data/big_orders.csv")
peak_full = tracemalloc.get_traced_memory()[1]
tracemalloc.stop()
print("peak full mb %.2f" % (peak_full / 1024 / 1024))
print("peak full mb round", int(round(peak_full / 1024 / 1024)))
del df
tracemalloc.start()
n = 0
for chunk in pd.read_csv("data/big_orders.csv", chunksize=20000):
    n += len(chunk)
    del chunk
peak_chunk = tracemalloc.get_traced_memory()[1]
tracemalloc.stop()
print("peak chunked mb %.2f" % (peak_chunk / 1024 / 1024))
print("peak chunked mb round", int(round(peak_chunk / 1024 / 1024)))
print("rows seen", n)
print("full over chunked %.2f" % (peak_full / peak_chunk))
print("full over chunked round", int(round(peak_full / peak_chunk)))

print("chunk size", 20000)
