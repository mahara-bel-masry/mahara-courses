def label(order_id, city):
    return order_id + " - " + city

print(label("1001", "Cairo"))
print(label("Cairo", "1001"))
print(label(city="Giza", order_id="1002"))
