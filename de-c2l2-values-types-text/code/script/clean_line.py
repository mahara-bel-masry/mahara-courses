line = "  1003 ; mona  said ; alexandria ; 2 ; 1,200.00"
print(repr(line))
parts = line.split(";")
print(parts)
parts = [p.strip() for p in parts]
print(parts)
print("split() with no argument:", repr("a  b   c".split()), "| split(' '):", repr("a  b   c".split(" ")))
print("strip only the edges:", repr("  mona  said ".strip()))
print("title:", "mona  said".title(), "| lower:", "SARA".lower(), "| upper:", "giza".upper())
print("join:", "-".join(["a", "b", "c"]))
print("startswith:", "1003".startswith("10"), "| endswith:", "x.csv".endswith(".csv"))
print("removed commas:", "1,200.00".replace(",", ""))
