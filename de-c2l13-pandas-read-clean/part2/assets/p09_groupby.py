"""Step 12 and 13: groupby, share of the total, and the status counts."""
from common import versions, money
from clean_lib import load, clean

def main():
    versions()
    df = clean(load())
    g = df.groupby("city").agg(orders=("order_id", "count"),
                               money=("revenue", "sum"),
                               mean=("revenue", "mean")).sort_values("money", ascending=False)
    total = g["money"].sum()
    g["share"] = g["money"] / total * 100
    print("city     orders  money        mean      share")
    for city, r in g.iterrows():
        print("%-8s %6d  %-11s  %-9s  %.2f%%" % (city, r["orders"], money(r["money"]),
                                                  money(r["mean"]), r["share"]))
    print("totals   %6d  %-11s  %-9s  %.2f%%" % (int(g["orders"].sum()), money(total),
                                                  money(df["revenue"].mean()), g["share"].sum()))
    print("cities", len(g))
    print("status counts:")
    for s, n in df["status"].value_counts().items():
        print("  %-9s %d" % (s, n))
    print("orders by qty bucket:")
    print(df.assign(bucket=(df["qty"] >= 5).map({True: "5 and up", False: "under 5"}))
            .groupby("bucket")["order_id"].count().to_string())

main()
