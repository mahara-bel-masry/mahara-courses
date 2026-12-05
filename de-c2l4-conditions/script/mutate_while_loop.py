# Removing items from a list while looping over it: the item right after a removal is skipped.
ids = ["1001", "1002", "1003", "1004", "1005"]
for i in ids:
    if i in ("1002", "1003"):
        ids.remove(i)
print("after removing inside the loop:", ids)
print("1003 was asked to go and stayed:", "1003" in ids)
print("---")
ids2 = ["1001", "1002", "1003", "1004", "1005"]
kept = [i for i in ids2 if i not in ("1002", "1003")]
print("with a new list:", kept)
print("---")
ids3 = ["1001", "1002", "1003", "1004", "1005"]
for i in list(ids3):
    if i in ("1002", "1003"):
        ids3.remove(i)
print("looping over a copy:", ids3)
