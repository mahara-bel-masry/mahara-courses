by_id = {"1001": ("1001", "Cairo", 3, 120.5)}
print("missing:", by_id.get("9999"))
print("missing with default:", by_id.get("9999", "not found"))
try:
    by_id["9999"]
except KeyError as e:
    print("KeyError:", e)
print("keys:", list(by_id))
