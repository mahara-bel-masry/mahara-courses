rows = [
    ("1001", "Cairo", 3, 120.50),
    ("1002", "Giza", 1, 45.00),
    ("1003", "Alexandria", 2, 1200.00),
    ("1004", "Cairo", 1, 80.00),
]
by_id = {r[0]: r for r in rows}
cities = {r[1] for r in rows}
print("one row as tuple:", rows[0])
print("lookup by id:", by_id["1003"])
print("unique cities:", sorted(cities))
print("total revenue:", round(sum(r[2] * r[3] for r in rows), 2))
print("revenue per city:")
for city in sorted(cities):
    total = sum(r[2] * r[3] for r in rows if r[1] == city)
    print(" ", city, round(total, 2))
