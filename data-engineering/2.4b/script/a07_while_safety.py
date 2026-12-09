# step 7: while loops need a brake - a counter that guarantees the exit.
import csv
f = open('data/dirty_orders.csv', newline='', encoding='utf-8')
reader = csv.DictReader(f)
i = 0
rows = 0
while i < 10:
    try:
        row = next(reader)
    except StopIteration:
        break
    rows += 1
    i += 1
print('rows read in the while loop:', rows)
print('loop stopped because the counter reached', i)
f.close()
print('a while loop without a counter or a break is a hang waiting to happen')
