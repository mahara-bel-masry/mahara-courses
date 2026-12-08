"""Floats and money: where the cents come from, and how we keep them."""
from decimal import Decimal
import pandas as pd
from common import versions, money
from clean_lib import load, clean

def main():
    versions()
    df = clean(load())
    f = df["revenue"].sum()
    print("float sum", repr(float(f)))
    print("float sum at two decimals", money(f))
    d = sum((Decimal(int(q)) * Decimal("%.2f" % p) for q, p in zip(df["qty"], df["price"])),
            Decimal("0"))
    print("decimal sum", "%.2f" % d)
    print("they agree at two decimals", money(f) == "%.2f" % d)
    diff = abs(Decimal(repr(float(f))) - d)
    print("raw gap", "%.10f" % float(diff))
    print("rows where the product has more than two decimals",
          int((abs(df["revenue"] - df["revenue"].round(2)) > 0).sum()))
    print("rows", len(df))
    print("mean from float", money(df["revenue"].mean()))
    print("mean from decimal", "%.2f" % (d / Decimal(len(df))))

main()
