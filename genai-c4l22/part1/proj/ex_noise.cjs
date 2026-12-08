'use strict';
const { makeLogger, freeTextLogger } = require('./log.js');
const { handleOrder } = require('./app.js');
const orders = [
  { id: 101, user: 7, items: [1, 2], total: 50 },
  { id: 102, user: 7, items: [], total: 0 },
  { id: 103, user: 9, items: [3], total: -5 },
  { id: 104, user: 9, items: [4], total: 80 },
];
const structured = [];
const free = [];
const sLog = makeLogger(structured);
const fLog = freeTextLogger(free);
for (const o of orders) handleOrder(o, sLog);
for (const o of orders) {
  fLog.info('order received for order ' + o.id + ' from user ' + o.user);
  if (o.items.length === 0) fLog.warn('empty order for order ' + o.id);
  else if (o.total < 0) fLog.error('negative total for order ' + o.id);
  else fLog.info('order accepted for order ' + o.id);
}
const parseable = structured.filter((l) => { try { JSON.parse(l); return true; } catch { return false; } }).length;
const fieldKeys = new Set();
for (const l of structured) for (const k of Object.keys(JSON.parse(l))) fieldKeys.add(k);
console.log(`orders=${orders.length}`);
console.log(`structured_lines=${structured.length}`);
console.log(`free_text_lines=${free.length}`);
console.log(`structured_parseable=${parseable}`);
console.log(`field_keys=${fieldKeys.size}`);
console.log(`field_keys_list=${[...fieldKeys].sort().join(',')}`);
console.log(`free_text_parseable=${free.filter((l) => { try { JSON.parse(l); return true; } catch { return false; } }).length}`);
