"""Step 9: filtering on the cleaned table, and the same filter written two ways."""
from common import versions, money
from clean_lib import load, clean

def main():
    versions()
    df = clean(load())
    cairo = df[df["city"] == "cairo"]
    print("cairo rows", len(cairo), "| money", money(cairo["revenue"].sum()))
    big_paid = df[(df["status"] == "paid") & (df["price"] > 500)]
    print("paid with a unit price over 500", len(big_paid),
          "| money", money(big_paid["revenue"].sum()))
    cairo_big = df[(df["city"] == "cairo") & (df["price"] > 500)]
    print("cairo with a unit price over 500", len(cairo_big))
    same = df.query("status == 'paid' and price > 500")
    print("query() gives", len(same), "| identical", len(same) == len(big_paid))
    print("statuses", ", ".join(sorted(df["status"].unique())))
    print("cities", ", ".join(sorted(df["city"].unique())))
    print("rows", len(df), "| columns", df.shape[1])

main()
