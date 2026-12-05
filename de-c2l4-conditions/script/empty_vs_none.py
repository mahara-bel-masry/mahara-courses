# An empty string is not None. Both are falsy, but they mean different things.
city = ""
missing = None
print("city:", repr(city), "| bool:", bool(city), "| is None:", city is None, "| == '':", city == "")
print("missing:", repr(missing), "| bool:", bool(missing), "| is None:", missing is None, "| == '':", missing == "")
print("---")
print("if not city catches both:", not city, not missing)
print("only 'is None' tells them apart:", city is None, missing is None)
print("---")
print("city.title() on empty:", repr(city.title()))
try:
    missing.title()
except AttributeError as e:
    print("missing.title() raises AttributeError:", e)
