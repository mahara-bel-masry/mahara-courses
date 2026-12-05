for text in ["42", "4.5", "12,5", " 7 ", "", "abc"]:
    try:
        print(f"int({text!r}) ->", int(text))
    except ValueError as e:
        print(f"int({text!r}) -> ValueError: {e}")
print("float('4.5') ->", float("4.5"))

for text in ["1,200.00"]:
    for fn in (int, float):
        try:
            print(f"{fn.__name__}({text!r}) ->", fn(text))
        except ValueError as e:
            print(f"{fn.__name__}({text!r}) -> ValueError: {e}")
print("str(42) + '1' ->", str(42) + "1")
try:
    print(42 + "1")
except TypeError as e:
    print("42 + '1' -> TypeError:", e)
