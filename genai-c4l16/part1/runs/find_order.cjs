'use strict';
// find the failing order in both logs: by field in one, by text search in the other
const fs = require('fs');
const path = require('path');

const prose = fs.readFileSync(path.join(__dirname, 'logs', 'prose.log'), 'utf8').trim().split('\n');
const struct = fs.readFileSync(path.join(__dirname, 'logs', 'struct.log'), 'utf8').trim().split('\n');
const structHit = struct.map(function (l) { return JSON.parse(l); })
  .filter(function (o) { return o.level === 'error' && o.orderId === 'ord-2'; });
const proseHit = prose.filter(function (l) { return l.indexOf('BAD BAD:') !== -1 && l.indexOf('orderId=ord-2') !== -1; });
if (structHit.length !== 1) throw new Error('the structured log did not hold exactly one error for the failing order');
if (proseHit.length !== 1) throw new Error('the prose log did not hold exactly one error for the failing order');
if (proseHit[0].indexOf(structHit[0].msg) === -1) throw new Error('the two hits were not about the same event');
console.log('the failing order was found by its field in the structured log and by text search in the prose log');
console.log('exit 0');
