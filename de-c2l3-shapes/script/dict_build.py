rows = [
    ("1001", "Cairo", 3, 120.50),
    ("1002", "Giza", 1, 45.00),
    ("1003", "Alexandria", 2, 1200.00),
]
by_id = {}
for row in rows:
    by_id[row[0]] = row
print("keys:", list(by_id))
print("one row:", by_id["1002"])
print("city of 1003:", by_id["1003"][1])
print("len:", len(by_id))
print("total qty:", sum(r[2] for r in by_id.values()))
