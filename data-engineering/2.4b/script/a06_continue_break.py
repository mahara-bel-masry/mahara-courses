# step 6: continue skips one row, break stops the whole loop.
import csv
rows = list(csv.DictReader(open('data/dirty_orders.csv', newline='', encoding='utf-8')))
seen = 0
skipped = 0
for r in rows:
    if not r['city']:
        skipped += 1
        continue
    seen += 1
print('after continue: seen %d | skipped %d' % (seen, skipped))
bad_seen = 0
stop_at = None
for i, r in enumerate(rows):
    if not r['city']:
        bad_seen += 1
        if bad_seen == 25:
            stop_at = i
            break
print('index of the 25th bad row:', stop_at)
print('break stopped at row %d of %d' % (stop_at, len(rows)))
