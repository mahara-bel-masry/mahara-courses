from common import versions
versions()

import os
import pandas as pd

path = "data/big_orders.csv"
size = os.path.getsize(path)
df = pd.read_csv(path)
deep = int(df.memory_usage(deep=True).sum())
print("file bytes", size)
print("rows", len(df), "cols", len(df.columns))
print("deep bytes in ram", deep)
print("ram over file %.2f" % (deep / size))
print("mb file %.2f  mb ram %.2f" % (size / 1024 / 1024, deep / 1024 / 1024))
print("mb file round", int(round(size / 1024 / 1024)), "mb ram round", int(round(deep / 1024 / 1024)))
print("projection file x20 mb", int(round(size * 20 / 1024 / 1024)))
print("projection ram x20 mb", int(round(deep * 20 / 1024 / 1024)))
print("cpu count on this machine", os.cpu_count())
print("pandas uses one core for read_csv")

print("ram over file round", int(round(deep / size)))
