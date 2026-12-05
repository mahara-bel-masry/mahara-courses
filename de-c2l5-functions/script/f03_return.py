def show_total(qty, price):
    print("inside show_total:", qty * price)

def get_total(qty, price):
    return qty * price

a = show_total(3, 120.5)
b = get_total(3, 120.5)
print("a:", a)
print("b:", b)
print("b plus ten:", b + 10)
