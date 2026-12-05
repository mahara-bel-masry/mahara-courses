from cleaning import clean_rows, summarize

if __name__ == "__main__":
    with open("data/rows.txt", encoding="utf-8") as f:
        lines = f.readlines()
    kept, rejected = clean_rows(lines)
    revenue, distinct = summarize(kept)
    print("rows read:", len(lines))
    print("kept:", len(kept))
    print("rejected:", len(rejected))
    print("revenue:", revenue)
    for row in rejected:
        print("  rejected", row)
