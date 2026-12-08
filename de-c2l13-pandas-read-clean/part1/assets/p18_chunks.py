"""Reading a file in pieces: the same numbers, a smaller bite."""
import pandas as pd
from common import versions

def main():
    versions()
    total = 0
    empty_city = 0
    pieces = 0
    for chunk in pd.read_csv("data/orders.csv", dtype=str, keep_default_na=False, chunksize=250):
        pieces += 1
        total += len(chunk)
        empty_city += int((chunk["city"] == "").sum())
        print("piece %d rows %d empty city in piece %d memory %d" %
              (pieces, len(chunk), int((chunk["city"] == "").sum()),
               int(chunk.memory_usage(deep=True).sum())))
    print("pieces", pieces, "| rows", total, "| empty city", empty_city)
    whole = pd.read_csv("data/orders.csv", dtype=str, keep_default_na=False)
    print("same rows as one read", total == len(whole))
    print("same empty city count", empty_city == int((whole["city"] == "").sum()))
    print("whole memory", int(whole.memory_usage(deep=True).sum()))

main()
