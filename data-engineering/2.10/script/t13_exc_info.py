# step 14: logging an exception with its traceback
import logging
logging.basicConfig(filename='data/exc.log', filemode='w', level=logging.INFO,
                    format='%(levelname)s %(message)s')
log = logging.getLogger('orders')
try:
    int('two')
except ValueError:
    log.error('could not read qty', exc_info=True)
for h in logging.getLogger('').handlers:
    h.flush()
txt = open('data/exc.log', encoding='utf-8').read().rstrip().split('\n')
print('lines in the log: %d' % len(txt))
for ln in txt[:3]:
    print(ln)
print('...')
print('last line: %s' % txt[-1])
