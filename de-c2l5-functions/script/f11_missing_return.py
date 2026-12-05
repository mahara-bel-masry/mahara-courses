def total(qty, price):
    print("total:", qty * price)

kept = [("1001", "Cairo", 3, 120.5), ("1002", "Giza", 1, 45.0)]
try:
    revenue = sum(total(qty, price) for _, _, qty, price in kept)
    print("revenue:", revenue)
except TypeError as e:
    print("TypeError:", e)
