# step 13: the log and the counts say the same thing
import logging, json
logging.basicConfig(filename='data/run.log', filemode='w', level=logging.INFO,
                    format='%(levelname)s %(message)s')
from pipeline import run
rep = run('data/orders.csv')
logging.getLogger('orders').info('clean %d total %.2f', rep['clean'], rep['total'])
for h in logging.getLogger('').handlers:
    h.flush()
txt = open('data/run.log', encoding='utf-8').read().strip().split('\n')
warn = [l for l in txt if l.startswith('WARNING')]
print('log lines: %d | warning lines: %d' % (len(txt), len(warn)))
print('clean: %d | bad: %d' % (rep['clean'], sum(rep['counts'].values())))
for r in sorted(rep['counts']):
    print('%-14s %d' % (r, rep['counts'][r]))
