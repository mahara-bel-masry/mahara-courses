'use strict';
// split the structured log by level and match the levels against the traffic
const fs = require('fs');
const path = require('path');
const traffic = require('./proj_shop/traffic.js');

const lines = fs.readFileSync(path.join(__dirname, 'logs', 'struct.log'), 'utf8').trim().split('\n')
  .map(function (l) { return JSON.parse(l); });
const errors = lines.filter(function (o) { return o.level === 'error'; });
const warns = lines.filter(function (o) { return o.level === 'warn'; });
const failing = traffic.filter(function (e) { return e.items === 0; });
const free = traffic.filter(function (e) { return e.price === 0 && e.items > 0; });
if (errors.length !== failing.length) throw new Error('error line count does not match the failing orders');
if (warns.length !== free.length) throw new Error('warn line count does not match the free orders');
if (!errors.every(function (o) { return o.orderId === failing[0].id; })) throw new Error('an error line points at the wrong order');
console.log('every failing order produced exactly one error line in the structured log');
console.log('exit 0');
