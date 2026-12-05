# Empty, zero and None are all falsy; a string holding a character is not.
values = ["", "0", "Cairo", 0, 1, [], [0], None, False, True]
for v in values:
    print(repr(v), "->", bool(v))
print("---")
city = ""
if not city:
    print("empty city caught by 'not city'")
city2 = "0"
if not city2:
    print("this line does not run: '0' is a non-empty string")
else:
    print("'0' as text is truthy")
