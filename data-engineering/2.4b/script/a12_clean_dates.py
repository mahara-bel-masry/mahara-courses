# step 12: cleaning step three - two date formats in one column.
import csv
from datetime import date
def to_date(v):
    v = v.strip()
    for fmt in ('%Y-%m-%d', '%d/%m/%Y'):
        try:
            from datetime import datetime
            return datetime.strptime(v, fmt).date(), None
        except ValueError:
            continue
    return None, 'date not recognised'

rows = list(csv.DictReader(open('data/dirty_orders.csv', newline='', encoding='utf-8')))
ok = 0
bad = 0
formats = {}
for r in rows:
    d, err = to_date(r['order_date'])
    if d:
        ok += 1
        formats['dash' if '-' in r['order_date'] else 'slash'] = formats.get('dash' if '-' in r['order_date'] else 'slash', 0) + 1
    else:
        bad += 1
print('dates parsed:', ok)
print('dates rejected:', bad)
print('by shape:', formats)
print('first and last:', rows[0]['order_date'], '|', rows[-1]['order_date'])
