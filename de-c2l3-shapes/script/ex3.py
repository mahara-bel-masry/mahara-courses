rows = []
with open("data/rows.txt", encoding="utf-8") as f:
    for line in f:
        rows.append(tuple(line.strip().split("|")))
cities = {r[1].strip().title() for r in rows}
print("unique cities:", sorted(cities))
print("count:", len(cities))
