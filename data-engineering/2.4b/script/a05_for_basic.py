# step 5: the loop over rows - one pass, two counters, no surprises.
import csv
clean = 0
bad = 0
with open('data/dirty_orders.csv', newline='', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        if row['city'] and row['price'] and row['qty'].lstrip('-').isdigit():
            clean += 1
        else:
            bad += 1
print('clean:', clean)
print('bad:', bad)
print('total:', clean + bad)
print('check: clean + bad == rows read')
