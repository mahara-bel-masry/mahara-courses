'use strict';
// the converted pricing module: same decisions as the old service,
// every line carries the shared request id it was given
function makePricing(logger) {
  return {
    price: function (ev, rid) {
      if (ev.items === 0) {
        logger.error('order failed', { rid: rid, orderId: ev.id, module: 'pricing', reason: 'empty order' });
        return false;
      }
      logger.info('order priced', { rid: rid, orderId: ev.id, module: 'pricing', total: ev.items * ev.price });
      if (ev.price === 0) logger.warn('free order needs review', { rid: rid, orderId: ev.id, module: 'pricing' });
      return true;
    },
  };
}
module.exports = { makePricing };
