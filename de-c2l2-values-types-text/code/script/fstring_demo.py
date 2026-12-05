name, qty, price = "Sara", 3, 1200.5
print(f"{name} bought {qty} at {price}")
print(f"{price:.2f} | {price:,.2f} | {price:>12,.2f}|")
print(f"{qty:03d} | {qty:<5}| {qty:^5}|")
print(f"{qty * price = }")
print(f"{0.256:.1%}")
print("{} and {}".format("a", "b"), "| %s" % "old style")
try:
    print(f"{name:.2f}")
except ValueError as e:
    print("f'{name:.2f}' -> ValueError:", e)
