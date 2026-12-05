values = [42, 3.5, "42", True, None, [1, 2], (1, 2), {"a": 1}]
for v in values:
    print(f"{v!r:<10} {type(v).__name__}")
