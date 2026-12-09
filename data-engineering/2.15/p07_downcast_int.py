from common import versions
versions()

import pandas as pd
import clean_lib

df = clean_lib.clean(clean_lib.load("data/orders.csv"))
q = df["qty"]
print("qty dtype", q.dtype, "bytes", int(q.memory_usage(deep=True)))
print("qty min", int(q.min()), "max", int(q.max()))
for t in ("int8", "int16", "int32"):
    c = q.astype(t)
    print("  %-6s bytes %d  same values %s" % (t, int(c.memory_usage(deep=True)),
          bool((c.astype("int64") == q).all())))
u = q.astype("uint8")
print("uint8 bytes", int(u.memory_usage(deep=True)), "same values",
      bool((u.astype("int64") == q).all()))
print("downcast via to_numeric", pd.to_numeric(q, downcast="integer").dtype)
big = pd.Series([100, 100], dtype="int8")
print("int8 100+100 =", int((big + 100).iloc[0]), "dtype", (big + 100).dtype)
print("int16 100+100 =", int((pd.Series([100, 100], dtype="int16") + 100).iloc[0]))
print("200 cast to int8 =", int(pd.Series([200]).astype("int8").iloc[0]))
try:
    pd.Series([200], dtype="int8")
    print("build int8 from 200 ok")
except Exception as e:
    print("build int8 from 200 failed:", type(e).__name__, str(e))

import numpy as np
print("int8 limits", int(np.iinfo("int8").min), int(np.iinfo("int8").max))
print("int16 limits", int(np.iinfo("int16").min), int(np.iinfo("int16").max))
print("value 120 cast to int8", int(pd.Series([120]).astype("int8").iloc[0]))

print("saving times", int(round(7488 / 1048)))
