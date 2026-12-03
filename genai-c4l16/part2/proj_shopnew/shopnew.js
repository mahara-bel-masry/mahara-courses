'use strict';
// the converted service: the same fixed stream as the old shop,
// now walking through three small modules under one shared request id
const { makeApi } = require('./api.js');
const { makePricing } = require('./pricing.js');
const { makeStorage } = require('./storage.js');
function run(logger, events) {
  const api = makeApi(logger);
  const pricing = makePricing(logger);
  const storage = makeStorage(logger);
  for (const ev of events) {
    const rid = api.accept(ev);
    if (!pricing.price(ev, rid)) continue;
    storage.store(ev, rid);
  }
}
module.exports = { run };
