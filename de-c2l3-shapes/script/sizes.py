import sys
row = ("1001", "Cairo", 3, 120.50)
print("tuple of 4:", sys.getsizeof(row))
print("list of the same 4:", sys.getsizeof(list(row)))
ids = ["100%d" % n for n in range(1, 10)] + ["1010", "1011"]
print("list of 11 ids:", sys.getsizeof(ids))
print("set of the same 11:", sys.getsizeof(set(ids)))
print("dict of the same 11:", sys.getsizeof({i: i for i in ids}))
rows = [row] * 11
print("list of 11 tuples:", sys.getsizeof(rows))
print("tuple of 11 tuples:", sys.getsizeof(tuple(rows)))
