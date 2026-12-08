"""Step 11: a computed column, checked against a plain loop."""
from decimal import Decimal
from common import versions, money
from clean_lib import load, clean

def main():
    versions()
    df = clean(load())
    column_sum = df["revenue"].sum()
    print("revenue column sum", money(column_sum))
    loop_sum = Decimal("0")
    for q, p in zip(df["qty"], df["price"]):
        loop_sum += Decimal(int(q)) * Decimal("%.2f" % p)
    print("loop sum", "%.2f" % loop_sum)
    print("both agree", money(column_sum) == "%.2f" % loop_sum)
    print("mean order revenue", money(df["revenue"].mean()))
    print("rows", len(df))

main()
