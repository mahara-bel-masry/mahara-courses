s = "Cairo,Giza"
print("len:", len(s))
print("s[0]:", s[0], "| s[-1]:", s[-1], "| s[0:5]:", s[0:5])
try:
    s[0] = "K"
except TypeError as e:
    print("s[0] = 'K' -> TypeError:", e)
t = s.replace("C", "K")
print("after replace, s:", s, "| t:", t)
print("'Giza' in s ->", "Giza" in s, "| s.find('Giza') ->", s.find("Giza"), "| s.find('Luxor') ->", s.find("Luxor"))
