"""Step 16: six checks on the cleaning rule itself."""
import pandas as pd
from common import versions
from clean_lib import load, audit, clean

def check(name, cond, got):
    print("%-38s %-5s %s" % (name, "OK" if cond else "FAIL", got))
    return cond

def main():
    versions()
    df = load()
    a = audit(df)
    ok = []
    ok.append(check("raw rows are 1000", a["rows"] == 1000, a["rows"]))
    ok.append(check("empty city counted 35", a["empty_city"] == 35, a["empty_city"]))
    ok.append(check("qty word counted 25", a["qty_word"] == 25, a["qty_word"]))
    out = clean(df)
    ok.append(check("kept rows are 920", len(out) == 920, len(out)))
    ok.append(check("no NaN in the result", int(out.isna().sum().sum()) == 0,
                    int(out.isna().sum().sum())))
    ok.append(check("revenue equals qty times price",
                    bool((abs(out["revenue"] - out["qty"] * out["price"]) < 0.0001).all()),
                    "max gap %.6f" % float((out["revenue"] - out["qty"] * out["price"]).abs().max())))
    print("passed", sum(ok), "of", len(ok))

main()
