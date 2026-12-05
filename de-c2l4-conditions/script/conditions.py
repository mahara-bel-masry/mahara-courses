qty = 3
price = 120.5
if qty == 0:
    print("qty is zero: skip")
elif qty < 0:
    print("qty is negative: reject")
else:
    print("qty ok:", qty)
total = qty * price
if total > 300:
    print("big order:", total)
else:
    print("small order:", total)
city = ""
if not city:
    print("city empty")
if city is None:
    print("city is None")
else:
    print("city is not None")
print("bool of empty string:", bool(city))
print("bool of zero:", bool(0))
