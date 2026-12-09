# step 12: the log goes to a file, so it survives the terminal
import logging, os
for h in list(logging.getLogger('').handlers):
    logging.getLogger('').removeHandler(h)
logging.basicConfig(filename='data/run.log', filemode='w', level=logging.INFO,
                    format='%(levelname)s %(message)s')
log = logging.getLogger('orders')
log.info('started')
log.warning('rejected one row')
log.info('finished')
for h in logging.getLogger('').handlers:
    h.flush()
lines = open('data/run.log', encoding='utf-8').read().strip().split('\n')
print('log lines: %d' % len(lines))
for ln in lines:
    print(ln)
print('bytes: %d' % os.path.getsize('data/run.log'))
