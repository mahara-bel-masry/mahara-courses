# step 15: the full run, with the numbers checked against the seed
import json, logging
logging.basicConfig(filename='data/run.log', filemode='w', level=logging.INFO,
                    format='%(levelname)s %(message)s')
from pipeline import run
exp = json.load(open('data/expected.json', encoding='utf-8'))
rep = run('data/orders.csv')
bad = sum(rep['counts'].values())
print('rows: %d' % (rep['clean'] + bad))
print('clean: %d' % rep['clean'])
print('bad: %d' % bad)
for r in sorted(rep['counts']):
    print('%-14s %d' % (r, rep['counts'][r]))
assert rep['clean'] + bad == exp['rows'], 'row count'
assert rep['clean'] == exp['clean'], 'clean count'
print('total: %.2f' % rep['total'])
print('checks ok')
