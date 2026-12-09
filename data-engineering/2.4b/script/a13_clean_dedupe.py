# step 13: cleaning step four - duplicate order ids, and which copy wins.
import csv
rows = list(csv.DictReader(open('data/dirty_orders.csv', newline='', encoding='utf-8')))
ids = [r['order_id'] for r in rows]
print('rows:', len(rows))
print('distinct order ids:', len(set(ids)))
print('duplicate rows:', len(rows) - len(set(ids)))
last = {}
for r in rows:
    last[r['order_id']] = r
first = {}
for r in rows:
    first.setdefault(r['order_id'], r)
print('keep last gives:', len(last), 'rows')
print('keep first gives:', len(first), 'rows')
print('same count, different data: the rule decides which row survives')
