by_id = {"1001": ("1001", "Cairo", 3)}
try:
    by_id[["1001"]] = "value"
except TypeError as e:
    print("TypeError:", e)
print("keys after the try:", list(by_id))
