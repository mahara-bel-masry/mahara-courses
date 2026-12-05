def total_price(qty, price):
    return qty * price

print("the definition ran, but nothing was called yet")
first = total_price(3, 120.5)
print("first:", first)
print("second call:", total_price(2, 45.0))
print("first is still:", first)
