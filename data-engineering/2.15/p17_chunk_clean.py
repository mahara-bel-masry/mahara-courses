from common import versions
versions()

import pandas as pd
import clean_lib

kept = 0
rev = 0.0
for i, chunk in enumerate(pd.read_csv("data/orders.csv", chunksize=250,
                                      dtype=str, keep_default_na=False), 1):
    c = clean_lib.clean(chunk)
    kept += len(c)
    rev += float(c["revenue"].sum())
    print("chunk %d in %d kept %d" % (i, len(chunk), len(c)))
full = clean_lib.clean(clean_lib.load("data/orders.csv"))
print("chunked kept", kept, "full clean", len(full))
print("chunked revenue %.2f" % rev)
print("full revenue %.2f" % float(full["revenue"].sum()))
print("same rows", kept == len(full))
print("same revenue", abs(rev - float(full["revenue"].sum())) < 0.01)

print("kept rows", kept)
print("chunk rows in", 250)
