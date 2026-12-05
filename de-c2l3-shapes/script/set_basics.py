cities = ["Cairo", "Giza", "Alexandria", "CAIRO", "giza", "Cairo", "Luxor"]
unique = set(cities)
print("list:", cities)
print("count of list:", len(cities))
print("count of set:", len(unique))
print("set sorted:", sorted(unique))
a = {"Cairo", "Giza"}
b = {"Giza", "Luxor"}
print("union:", sorted(a | b))
print("intersection:", sorted(a & b))
print("difference:", sorted(a - b))
