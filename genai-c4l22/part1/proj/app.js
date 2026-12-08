'use strict';
const { makeLogger } = require('./log.js');
function handleOrder(order, log) {
  log.info('order received', { order_id: order.id, user_id: order.user, items: order.items.length });
  if (order.items.length === 0) {
    log.warn('empty order', { order_id: order.id, user_id: order.user });
    return { ok: false };
  }
  if (order.total < 0) {
    log.error('negative total', { order_id: order.id, user_id: order.user, total: order.total });
    return { ok: false };
  }
  log.info('order accepted', { order_id: order.id, user_id: order.user, total: order.total });
  return { ok: true };
}
module.exports = { handleOrder };
