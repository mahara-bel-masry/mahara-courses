rows = ["1001", "1002", "1003", "1004"]
for r in rows:
    if r != "1002":
        rows.remove(r)
print("left after removing while looping:", rows)
