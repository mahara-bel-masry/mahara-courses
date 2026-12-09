# builds data/orders.csv with known faults + data/expected.json with the counts
import csv, json, random
random.seed(210)
N = 1200
EMPTY_CITY, QTY_WORD, QTY_NEG, PRICE_COMMA, STATUS_CASE = 40, 25, 30, 20, 15
cities = ['cairo', 'giza', 'alex', 'tanta', 'asyut']
statuses = ['paid', 'refunded', 'shipped']
rows = []
for i in range(1, N + 1):
    rows.append({'order_id': str(10000 + i), 'city': random.choice(cities),
                 'qty': str(random.randint(1, 9)), 'price': '%.2f' % random.uniform(20, 900),
                 'status': random.choice(statuses)})
idx = random.sample(range(N), EMPTY_CITY + QTY_WORD + QTY_NEG + PRICE_COMMA + STATUS_CASE)
p = 0
for k in range(EMPTY_CITY):
    rows[idx[p]]['city'] = ''; p += 1
for k in range(QTY_WORD):
    rows[idx[p]]['qty'] = 'two'; p += 1
for k in range(QTY_NEG):
    rows[idx[p]]['qty'] = '-' + rows[idx[p]]['qty']; p += 1
for k in range(PRICE_COMMA):
    v = float(rows[idx[p]]['price']); rows[idx[p]]['price'] = '%.2f' % v
    rows[idx[p]]['price'] = '1,' + rows[idx[p]]['price']; p += 1
for k in range(STATUS_CASE):
    rows[idx[p]]['status'] = rows[idx[p]]['status'].title(); p += 1
with open('data/orders.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['order_id', 'city', 'qty', 'price', 'status'])
    w.writeheader(); w.writerows(rows)
exp = {'rows': N, 'empty_city': EMPTY_CITY, 'qty_word': QTY_WORD, 'qty_negative': QTY_NEG,
       'price_comma': PRICE_COMMA, 'status_case': STATUS_CASE}
exp['bad'] = sum(exp[k] for k in ('empty_city', 'qty_word', 'qty_negative', 'price_comma', 'status_case'))
exp['clean'] = N - exp['bad']
with open('data/expected.json', 'w', encoding='utf-8') as f:
    json.dump(exp, f, indent=2); f.write('\n')
print('rows written: %d' % N)
print('injected: empty city %d | qty word %d | qty negative %d | price comma %d | status case %d'
      % (EMPTY_CITY, QTY_WORD, QTY_NEG, PRICE_COMMA, STATUS_CASE))
print('bad total: %d' % exp['bad'])
print('expected clean: %d' % exp['clean'])
import os
print('orders.csv bytes: %d' % os.path.getsize('data/orders.csv'))
