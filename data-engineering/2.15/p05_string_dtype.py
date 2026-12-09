from common import versions
versions()

import pandas as pd

df = pd.read_csv("data/orders.csv", dtype=str, keep_default_na=False)
obj = df["city"]
st = obj.astype("string")
print("object dtype", obj.dtype)
print("string dtype", st.dtype)
print("object bytes", int(obj.memory_usage(deep=True)))
print("string bytes", int(st.memory_usage(deep=True)))
print("object upper ok", bool(obj.str.upper().equals(st.str.upper().astype(str))))
with_na = pd.Series(["cairo", None, "giza"], dtype="string")
print("string keeps None as", with_na.isna().tolist())
print("string value at 1", repr(with_na.iloc[1]))
mixed = pd.Series(["cairo", None, "giza"])
print("object value at 1", repr(mixed.iloc[1]), "dtype", mixed.dtype)
