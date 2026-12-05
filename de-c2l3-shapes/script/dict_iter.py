counts = {"Cairo": 1, "Giza": 2}
try:
    for city in counts:
        if city == "Giza":
            del counts[city]
except RuntimeError as e:
    print("RuntimeError:", e)
counts = {"Cairo": 1, "Giza": 2}
for city in list(counts):
    if city == "Giza":
        del counts[city]
print("after safe delete:", counts)
