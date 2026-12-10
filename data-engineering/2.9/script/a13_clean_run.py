# step 14: the full run, with checks that fail loudly
from pipeline import run
report = run('data/events.jsonl')
expected = {'empty': 100, 'broken json': 200, 'missing amount': 500, 'non numeric': 700,
            'negative': 400, 'bad ts': 300}
bad = sum(report['counts'].values())
print('lines: %d' % (report['clean'] + bad))
print('clean: %d' % report['clean'])
print('bad: %d' % bad)
for r in sorted(expected):
    print('%-15s %d (expected %d)' % (r, report['counts'][r], expected[r]))
assert report['counts'] == expected, 'counts do not match the injected faults'
assert report['clean'] == 47800, 'clean count is wrong'
assert report['clean'] + bad == 50000, 'line count is wrong'
print('total amount: %.2f' % report['total'])
print('checks ok')
