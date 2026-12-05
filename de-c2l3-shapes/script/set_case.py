cities = {"Cairo", "Giza", "Alexandria", "CAIRO", "giza"}
print("count as typed:", len(cities))
print("Cairo in set:", "Cairo" in cities)
print("cairo in set:", "cairo" in cities)
print("CAIRO in set:", "CAIRO" in cities)
titled = {c.title() for c in cities}
print("count after title:", len(titled))
print("sorted after title:", sorted(titled))
