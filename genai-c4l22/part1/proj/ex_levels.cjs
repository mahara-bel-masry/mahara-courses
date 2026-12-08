'use strict';
const { makeLogger } = require('./log.js');
const { handleOrder } = require('./app.js');
const sink = [];
const log = makeLogger(sink);
const orders = [
  { id: 101, user: 7, items: [1, 2], total: 50 },
  { id: 102, user: 7, items: [], total: 0 },
  { id: 103, user: 9, items: [3], total: -5 },
  { id: 104, user: 9, items: [4], total: 80 },
];
for (const o of orders) handleOrder(o, log);
const parsed = sink.map((l) => JSON.parse(l));
const count = (lv) => parsed.filter((p) => p.level === lv).length;
console.log(`lines=${parsed.length}`);
console.log(`info=${count('info')}`);
console.log(`warn=${count('warn')}`);
console.log(`error=${count('error')}`);
console.log(`messages_unique=${new Set(parsed.map((p) => p.message)).size}`);
console.log(`messages_list=${[...new Set(parsed.map((p) => p.message))].sort().join(' | ')}`);
