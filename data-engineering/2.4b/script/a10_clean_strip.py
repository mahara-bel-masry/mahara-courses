# step 10: cleaning step one - normalise text before you compare it.
import csv
raw = []
with open('data/dirty_orders.csv', newline='', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        raw.append(r)
def norm(v):
    return v.strip().lower()
statuses_raw = sorted(set(r['status'] for r in raw))
statuses_clean = sorted(set(norm(r['status']) for r in raw))
print('status values before:', statuses_raw)
print('status values after :', statuses_clean)
print('distinct before:', len(statuses_raw), '| after:', len(statuses_clean))
empty_city = sum(1 for r in raw if not r['city'].strip())
print('rows with an empty city:', empty_city)
