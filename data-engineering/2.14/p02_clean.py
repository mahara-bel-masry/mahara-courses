from common import versions

versions()

import clean_lib

raw = clean_lib.load("data/orders.csv")
audit = clean_lib.audit(raw)
for k, v in audit.items():
    print(k, v)
df = clean_lib.clean(raw)
print("clean rows", len(df), "cities", df.city.nunique(), "statuses", df.status.nunique())
print("revenue %.2f" % df.revenue.sum())
