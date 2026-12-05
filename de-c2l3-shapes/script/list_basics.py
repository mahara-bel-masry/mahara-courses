line = "1001|Cairo|3|120.50"
fields = line.split("|")
print("fields:", fields)
print("len:", len(fields))
print("first:", fields[0])
print("last:", fields[-1])
print("middle:", fields[1:3])
print("count of Cairo:", fields.count("Cairo"))
print("index of 3:", fields.index("3"))
fields.append("EGP")
print("after append:", fields)
print("len now:", len(fields))
fields[1] = "Giza"
print("after change:", fields)
