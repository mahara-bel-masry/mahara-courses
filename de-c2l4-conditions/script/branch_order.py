# Why the order of conditions changes the answer: the same value, two orders.
def classify_first(qty):
    if qty >= 0:
        return "ok"
    elif qty == 0:
        return "zero"
    else:
        return "negative"

def classify_second(qty):
    if qty == 0:
        return "zero"
    elif qty < 0:
        return "negative"
    else:
        return "ok"

for q in (3, 0, -2):
    print("qty", q, "| first order:", classify_first(q), "| second order:", classify_second(q))
print("---")
print("0 >= 0 is", 0 >= 0)
print("branch reached for qty=0 in first order:", classify_first(0))
