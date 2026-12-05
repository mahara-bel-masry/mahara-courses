a = ["1001", "Cairo", "3"]
b = a
b.append("120.50")
print("a:", a)
print("b:", b)
print("a is b:", a is b)
c = a.copy()
c.append("copied")
print("a after c:", a)
print("c:", c)
print("a is c:", a is c)
