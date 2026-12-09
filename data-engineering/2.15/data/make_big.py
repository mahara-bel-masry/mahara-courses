# builds data/big_orders.csv: 200000 rows, same five columns as orders.csv plus order_date
import csv, random
SEED = 215
N = 200000
random.seed(SEED)
cities = ['cairo', 'giza', 'alex', 'tanta', 'asyut']
statuses = ['paid', 'refunded', 'shipped']
with open('data/big_orders.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['order_id', 'city', 'qty', 'price', 'status', 'order_date'])
    for i in range(1, N + 1):
        y = 2024 + (i % 2)
        m = 1 + (i % 12)
        d = 1 + (i % 28)
        w.writerow([str(500000 + i), random.choice(cities), random.randint(1, 9),
                    '%.2f' % random.uniform(20, 900), random.choice(statuses),
                    '%04d-%02d-%02d' % (y, m, d)])
print('seed: %d' % SEED)
print('rows written: %d' % N)
