'use strict';
// the converted storage module: it never invents ids,
// it logs with the same shared id the entry module issued
function makeStorage(logger) {
  return {
    store: function (ev, rid) {
      logger.info('order stored', { rid: rid, orderId: ev.id, module: 'storage' });
    },
  };
}
module.exports = { makeStorage };
