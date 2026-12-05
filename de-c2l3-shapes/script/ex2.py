rows = []
with open("data/rows.txt", encoding="utf-8") as f:
    for line in f:
        rows.append(tuple(f.strip() for f in line.strip().split("|")))
by_id = {}
duplicates = []
for row in rows:
    if row[0] in by_id:
        duplicates.append(row[0])
    by_id[row[0]] = row
print("unique ids:", len(by_id))
print("duplicates:", duplicates)
