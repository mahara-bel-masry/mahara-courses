# step 11: count reasons instead of stopping at the first bad row
from pipeline import run
report = run('data/events.jsonl')
for r in sorted(report['counts']):
    print('%-15s %d' % (r, report['counts'][r]))
print('')
print('clean rows: %d' % report['clean'])
print('total amount: %.2f' % report['total'])
print('bad rows: %d' % sum(report['counts'].values()))
