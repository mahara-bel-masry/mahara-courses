# step 16: never trust a clean file you did not check.
import csv
from collections import Counter
rows = list(csv.DictReader(open('data/clean_orders.csv', newline='', encoding='utf-8')))
problems = Counter()
for r in rows:
    if not r['city']:
        problems['empty city'] += 1
    if int(r['qty']) <= 0:
        problems['qty not positive'] += 1
    if float(r['price']) <= 0:
        problems['price not positive'] += 1
    if r['status'] not in {'new', 'paid', 'shipped', 'refunded'}:
        problems['unknown status'] += 1
    if len(r['order_date']) != 10:
        problems['bad date'] += 1
ids = [r['order_id'] for r in rows]
print('rows:', len(rows))
print('distinct ids:', len(set(ids)))
print('problems found:', dict(problems) if problems else 'none')
print('status counts:', dict(sorted(Counter(r['status'] for r in rows).items())))
print('cities:', dict(sorted(Counter(r['city'] for r in rows).items())))
print('total revenue: %.2f' % sum(int(r['qty']) * float(r['price']) for r in rows))
print('a clean file is one that passes its own checks, not one that looks fine')
