# 120k dirty order rows: the file the whole lesson cleans.
import csv, os, random
random.seed(24)
CITIES = ['cairo', 'giza', 'alex', 'mansoura', 'asyut']
STATUS = ['new', 'paid', 'shipped', 'refunded']
os.makedirs('data', exist_ok=True)
path = 'data/dirty_orders.csv'
bad = dict(empty_city=0, empty_price=0, comma_price=0, na_price=0,
           neg_qty=0, text_qty=0, dup_id=0, messy_status=0, alt_date=0)
rows = []
for i in range(1, 120001):
    city = random.choice(CITIES)
    qty = random.randint(1, 5)
    price = round(random.uniform(20, 900), 2)
    status = random.choice(STATUS)
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    date = '2026-%02d-%02d' % (month, day)
    r = random.random()
    if r < 0.03:
        city = ''; bad['empty_city'] += 1
    elif r < 0.05:
        price = ''; bad['empty_price'] += 1
    elif r < 0.07:
        price = '{:,.2f}'.format(price); bad['comma_price'] += 1
    elif r < 0.08:
        price = 'N/A'; bad['na_price'] += 1
    elif r < 0.10:
        qty = -qty; bad['neg_qty'] += 1
    elif r < 0.11:
        qty = 'two'; bad['text_qty'] += 1
    elif r < 0.14:
        status = random.choice(['PAID', ' paid ', 'Paid', 'SHIPPED']); bad['messy_status'] += 1
    elif r < 0.16:
        date = '%02d/%02d/2026' % (day, month); bad['alt_date'] += 1
    rows.append([i, city, qty, price, status, date])
# duplicate ids: rewrite 4,000 rows with an id already used
for _ in range(4000):
    j = random.randrange(len(rows))
    k = random.randrange(len(rows))
    rows[j][0] = rows[k][0]
    bad['dup_id'] += 1
with open(path, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['order_id', 'city', 'qty', 'price', 'status', 'order_date'])
    w.writerows(rows)
print('rows: %d' % len(rows))
print('columns: 6 -> order_id, city, qty, price, status, order_date')
print('file: %s size_bytes: %d' % (path, os.path.getsize(path)))
for k in sorted(bad):
    print('injected %-12s %d' % (k, bad[k]))
print('seed: 24 (same file on every run)')
