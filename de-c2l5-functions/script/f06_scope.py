limit = 10

def read_outside():
    return limit

def write_inside():
    limit = 99
    return limit

def add_reason(reason):
    reasons.append(reason)

def local_name():
    row = 5
    return row

reasons = []
print("read outside:", read_outside())
print("inside value:", write_inside())
print("outside after:", limit)
local_name()
try:
    print(row)
except NameError as e:
    print("NameError:", e)
add_reason("empty city")
add_reason("not a number")
print("reasons:", reasons)
