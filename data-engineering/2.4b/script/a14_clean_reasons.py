# step 14: the rejection report - every rejected row says why.
import csv
from collections import Counter
def check(r):
    if not r['city'].strip():
        return 'empty city'
    try:
        q = int(r['qty'])
    except ValueError:
        return 'qty not an integer'
    if q <= 0:
        return 'qty not positive'
    p = r['price'].strip().replace(',', '')
    if p.upper() == 'N/A' or p == '':
        return 'price missing'
    try:
        if float(p) <= 0:
            return 'price not positive'
    except ValueError:
        return 'price not a number'
    return None

reasons = Counter()
kept = 0
rows = list(csv.DictReader(open('data/dirty_orders.csv', newline='', encoding='utf-8')))
for r in rows:
    why = check(r)
    if why:
        reasons[why] += 1
    else:
        kept += 1
print('rows:', len(rows))
print('kept:', kept)
for k, v in reasons.most_common():
    print('  %-20s %6d' % (k, v))
print('rejected total:', sum(reasons.values()))
