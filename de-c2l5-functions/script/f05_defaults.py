def with_tax(price, rate=0.14):
    return round(price * (1 + rate), 2)

print("default:", with_tax(100))
print("positional:", with_tax(100, 0.05))
print("by name:", with_tax(rate=0.05, price=100))
