"""Step 10: sort by revenue, the top five and the cheapest row."""
from common import versions, money
from clean_lib import load, clean

def main():
    versions()
    df = clean(load())
    top = df.sort_values("revenue", ascending=False).head(5)
    print("top 5 by revenue:")
    for r in top.itertuples():
        print("  %d %-6s %s" % (r.order_id, r.city, money(r.revenue)))
    cheap = df.sort_values("revenue").iloc[0]
    print("cheapest row", int(cheap["order_id"]), "revenue", money(cheap["revenue"]))
    print("rows", len(df), "| sorted ascending first id", int(df.sort_values("revenue").iloc[0]["order_id"]))

main()
