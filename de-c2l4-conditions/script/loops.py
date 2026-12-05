rows = ["1001", "1002", "1003", "1004", "1005"]
for r in rows:
    if r == "1003":
        continue
    print("kept:", r)
print("---")
count = 0
for r in rows:
    count += 1
    if count == 3:
        break
print("stopped after:", count)
print("---")
n = 0
while n < 3:
    n += 1
    print("while pass", n)
print("---")
for i, r in enumerate(rows):
    print(i, r)
