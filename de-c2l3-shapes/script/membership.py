ids_list = ["100%d" % n for n in range(1, 10)] + ["1010", "1011"]
ids_set = set(ids_list)
queries = ["1001", "9999", "1005", "8888", "1011", "7777"]
hits_list = 0
hits_set = 0
for q in queries:
    if q in ids_list:
        hits_list += 1
    if q in ids_set:
        hits_set += 1
print("queries:", len(queries))
print("hits with list:", hits_list)
print("hits with set:", hits_set)
print("same answer:", hits_list == hits_set)
print("1001 in set:", "1001" in ids_set)
print("9999 in set:", "9999" in ids_set)
