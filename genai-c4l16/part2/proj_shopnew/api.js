'use strict';
// the converted entry module: every request gets a shared id at the door,
// and the id travels with the order through the rest of the modules
function makeApi(logger) {
  return {
    accept: function (ev) {
      const rid = 'req-' + ev.id;
      logger.info('order received', { rid: rid, orderId: ev.id, module: 'api', card: ev.card });
      return rid;
    },
  };
}
module.exports = { makeApi };
