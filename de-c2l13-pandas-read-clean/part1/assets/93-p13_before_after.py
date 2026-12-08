"""Step 18 and 19: the same table before and after, side by side."""
from common import versions, money
from clean_lib import load, audit, clean

def main():
    versions()
    raw = load()
    a = audit(raw)
    df = clean(load())
    print("before  rows %d  columns %d  NaN cells %d  money 0.00" %
          (len(raw), raw.shape[1], int(raw.isna().sum().sum())))
    print("after   rows %d  columns %d  NaN cells %d  money %s" %
          (len(df), df.shape[1], int(df.isna().sum().sum()), money(df["revenue"].sum())))
    print("dropped %d | repaired %d | kept %d" %
          (a["empty_city"] + a["qty_word"] + a["qty_negative"],
           a["price_comma"] + a["status_case"], len(df)))
    print("cairo money %s | mean order %s" %
          (money(df[df["city"] == "cairo"]["revenue"].sum()), money(df["revenue"].mean())))
    print("kept == 890 + 30 ->", len(df) == 890 + 30)
    print("cities", len(df["city"].unique()), "| money", money(df["revenue"].sum()))

main()
