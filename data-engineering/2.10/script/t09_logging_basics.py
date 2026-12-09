# step 10: logging has levels, and the default level hides most of them
import logging
logging.basicConfig(format='%(levelname)s %(message)s')
log = logging.getLogger('orders')
log.debug('reading the file')
log.info('started')
log.warning('rejected one row')
log.error('cannot write the report')
print('')
print('only warning and error showed up: the default level is WARNING')
