from common import versions
versions()

import pandas as pd
import clean_lib

ok = 0
SPEC = {"order_id": "int64", "city": "category", "qty": "int16",
        "price": "float64", "status": "category"}
df = pd.read_csv("data/big_orders.csv", usecols=list(SPEC), dtype=SPEC)

assert str(df["city"].dtype) == "category"; ok += 1
assert str(df["qty"].dtype) == "int16"; ok += 1
assert len(df) == 200000; ok += 1
rev_spec = float((df["qty"].astype("float64") * df["price"]).sum())
plain = pd.read_csv("data/big_orders.csv", usecols=list(SPEC))
rev_plain = float((plain["qty"] * plain["price"]).sum())
assert abs(rev_spec - rev_plain) < 0.01; ok += 1
assert df.memory_usage(deep=True).sum() < plain.memory_usage(deep=True).sum(); ok += 1
clean = clean_lib.clean(clean_lib.load("data/orders.csv"))
assert len(clean) == 920; ok += 1
print("tests passed", ok)
print("revenue spec %.2f" % rev_spec)
print("clean rows", len(clean))

print("rows", len(df))
