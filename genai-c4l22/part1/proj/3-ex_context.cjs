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
const withOrder = parsed.filter((p) => 'order_id' in p).length;
const withUser = parsed.filter((p) => 'user_id' in p).length;
const errorLine = parsed.find((p) => p.level === 'error');
console.log(`lines=${parsed.length}`);
console.log(`lines_with_order_id=${withOrder}`);
console.log(`lines_with_user_id=${withUser}`);
console.log(`error_line_keys=${Object.keys(errorLine).sort().join(',')}`);
console.log(`error_line_order_id=${errorLine.order_id}`);
console.log(`error_line_user_id=${errorLine.user_id}`);
console.log(`error_line_total=${errorLine.total}`);
console.log(`traceable_without_search=${withOrder === parsed.length}`);
