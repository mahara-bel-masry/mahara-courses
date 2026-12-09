# step 15: the whole cleaning script - read, normalise, validate, dedupe, write.
import csv, os
from collections import Counter
from datetime import datetime

VALID = {'new', 'paid', 'shipped', 'refunded'}

def to_date(v):
    v = v.strip()
    for fmt in ('%Y-%m-%d', '%d/%m/%Y'):
        try:
            return datetime.strptime(v, fmt).date().isoformat(), None
        except ValueError:
            continue
    return None, 'bad date'

def clean_row(r):
    city = r['city'].strip().lower()
    status = r['status'].strip().lower()
    if not city:
        return None, 'empty city'
    if status not in VALID:
        return None, 'unknown status'
    try:
        qty = int(r['qty'])
    except ValueError:
        return None, 'qty not an integer'
    if qty <= 0:
        return None, 'qty not positive'
    p = r['price'].strip().replace(',', '')
    if p.upper() == 'N/A' or p == '':
        return None, 'price missing'
    try:
        price = float(p)
    except ValueError:
        return None, 'price not a number'
    if price <= 0:
        return None, 'price not positive'
    d, err = to_date(r['order_date'])
    if err:
        return None, err
    return dict(order_id=r['order_id'], city=city, qty=qty, price='%.2f' % price,
                status=status, order_date=d), None

rows = list(csv.DictReader(open('data/dirty_orders.csv', newline='', encoding='utf-8')))
reasons = Counter()
last = {}
validated = 0
for r in rows:
    out, why = clean_row(r)
    if why:
        reasons[why] += 1
        continue
    validated += 1
    last[out['order_id']] = out

clean = list(last.values())
fields = ['order_id', 'city', 'qty', 'price', 'status', 'order_date']
with open('data/clean_orders.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(clean)
print('rows read:', len(rows))
print('rows rejected by the checks:', sum(reasons.values()))
print('rows that passed the checks:', validated)
print('rows dropped as duplicates:', validated - len(clean))
print('rows written:', len(clean))
for k, v in reasons.most_common():
    print('  %-20s %6d' % (k, v))
print('output: data/clean_orders.csv size_bytes: %d' % os.path.getsize('data/clean_orders.csv'))
print('check: %d - %d - %d = %d' % (len(rows), sum(reasons.values()), validated - len(clean), len(clean)))
