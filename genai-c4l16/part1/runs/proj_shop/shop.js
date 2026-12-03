'use strict';
// the little order service of the lesson: it knows nothing about log formats,
// it just reports events through whatever logger it is given
function run(logger, events) {
  for (const ev of events) {
    logger.info('order received', { orderId: ev.id, card: ev.card });
    if (ev.items === 0) {
      logger.error('order failed', { orderId: ev.id, reason: 'empty order' });
      continue;
    }
    logger.info('order priced', { orderId: ev.id, total: ev.items * ev.price });
    if (ev.price === 0) {
      logger.warn('free order needs review', { orderId: ev.id });
    }
    logger.info('order stored', { orderId: ev.id });
  }
}
module.exports = { run };
