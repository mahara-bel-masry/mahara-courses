rows = []
with open("data/rows.txt", encoding="utf-8") as f:
    for line in f:
        fields = line.strip().split("|")
        rows.append(tuple(fields))
print("rows read:", len(rows))
print("first row:", rows[0])
