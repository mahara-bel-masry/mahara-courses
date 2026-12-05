row = ("1001", "Cairo", 3, 120.50)
print("row:", row)
print("city:", row[1])
order_id, city, qty, price = row
print("unpacked:", order_id, city, qty, price)
try:
    row[2] = 4
except TypeError as e:
    print("TypeError:", e)
print("pair as dict key:", {row[:2]: row[2]})
print("one item without comma:", type(("1001")))
print("one item with comma:", type(("1001",)))
