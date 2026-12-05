line = "1002;SARA HASSAN;Giza;1;45"
parts = line.split(";")
print("raw parts:", parts)
print("raw types:", [type(p).__name__ for p in parts])
order_id, name, city, qty, price = parts
row = (int(order_id), name, city, int(qty), float(price))
print("converted:", row)
print("converted types:", [type(v).__name__ for v in row])
print("qty * price =", row[3] * row[4], "| type:", type(row[3] * row[4]).__name__)
