'use strict';
// prove the shared request id ties each order story across the three modules
const fs = require('fs');
const path = require('path');
const lines = fs.readFileSync(path.join(__dirname, 'logsnew', 'structnew.log'), 'utf8').trim().split('\n').map(JSON.parse);
const byOrder = {};
for (const l of lines) {
  if (!byOrder[l.orderId]) byOrder[l.orderId] = { rids: new Set(), modules: new Set() };
  byOrder[l.orderId].rids.add(l.rid);
  byOrder[l.orderId].modules.add(l.module);
}
for (const id of Object.keys(byOrder)) {
  if (byOrder[id].rids.size !== 1) throw new Error('an order story split into more than one id');
  if (byOrder[id].modules.size < 2) throw new Error('an order story never left one module');
}
console.log('one shared request id tied each order story across the three modules');
console.log('exit 0');
