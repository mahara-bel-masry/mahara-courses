'use strict';
// sampling for the noisy stream: warnings and errors always pass,
// debug lines pass one in five by position, deterministically
const fs = require('fs');
const path = require('path');
const { makeLogger } = require('./log_lib.cjs');
const buf = [];
const log = makeLogger({ write: function (s) { buf.push(s); } }, 'shop');
for (let i = 0; i < 25; i++) log.debug('scan batch', { rid: 'req-scan', batch: i });
log.warn('free order needs review', { rid: 'req-ord-3', orderId: 'ord-3' });
log.error('order failed', { rid: 'req-ord-2', orderId: 'ord-2' });
const kept = [];
let seen = 0;
for (const line of buf) {
  const ev = JSON.parse(line);
  if (ev.level === 'debug') {
    if (seen % 5 === 0) kept.push(line);
    seen++;
  } else kept.push(line);
}
fs.writeFileSync(path.join(__dirname, 'logsnew', 'sampled.log'), kept.join(''));
const parsed = kept.map(JSON.parse);
const debugKept = parsed.filter(function (l) { return l.level === 'debug'; }).length;
const warnKept = parsed.filter(function (l) { return l.level === 'warn'; }).length;
const errorKept = parsed.filter(function (l) { return l.level === 'error'; }).length;
if (debugKept !== 5 || warnKept !== 1 || errorKept !== 1) throw new Error('sampling dropped the wrong lines');
console.log('sampling kept every warning and error line and one in five debug lines');
console.log('exit 0');
