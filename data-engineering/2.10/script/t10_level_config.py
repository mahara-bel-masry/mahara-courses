# step 11: the level is a decision you write down
import logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s %(name)s %(message)s')
log = logging.getLogger('orders')
log.debug('this is a detail nobody needs in production')
log.info('started')
log.warning('rejected one row')
log.error('cannot write the report')
print('')
print('with level INFO, debug stayed hidden and the other three showed up')
