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
const errors = parsed.filter((p) => p.level === 'error');
const user9 = parsed.filter((p) => p.user_id === 9);
const both = parsed.filter((p) => p.level === 'error' && p.user_id === 9);
console.log(`all_lines=${parsed.length}`);
console.log(`errors=${errors.length}`);
console.log(`user9_lines=${user9.length}`);
console.log(`error_and_user9=${both.length}`);
console.log(`error_order_ids=${errors.map((p) => p.order_id).join(',')}`);
console.log(`user9_order_ids=${[...new Set(user9.map((p) => p.order_id))].join(',')}`);
console.log(`filter_needs_parse=${parsed.every((p) => typeof p === 'object')}`);
