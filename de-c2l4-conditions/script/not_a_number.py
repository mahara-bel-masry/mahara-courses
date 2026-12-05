# Text that looks like a number and text that does not.
for text in ("3", "3.5", "x", "", " 7 "):
    try:
        value = int(text)
        print(repr(text), "-> int", value)
    except ValueError as e:
        print(repr(text), "-> ValueError:", e)
print("---")
try:
    print(int("3.5"))
except ValueError as e:
    print("int('3.5') ->", e)
print("float('3.5') ->", float("3.5"))
