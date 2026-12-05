rows = [("1003", "Alexandria", 2), ("1003", "Cairo", 5)]
by_id = {}
for row in rows:
    by_id[row[0]] = row
print("after duplicate ids:", by_id)
