'use strict';
// run the fixed stream through the converted modular service and keep the new log
const fs = require('fs');
const path = require('path');
const traffic = require('./proj_shop/traffic.js');
const shop2 = require('./proj_shopnew/shopnew.js');
const { makeLogger } = require('./log_lib.cjs');
const outPath = path.join(__dirname, 'logsnew', 'structnew.log');
const buf = [];
shop2.run(makeLogger({ write: function (s) { buf.push(s); } }, 'shop'), traffic);
fs.writeFileSync(outPath, buf.join(''));
// the claim is only printed after parity with the old structured log is verified
const oldLog = fs.readFileSync(path.join(__dirname, 'logs', 'struct.log'), 'utf8').trim().split('\n').map(JSON.parse);
const newLog = fs.readFileSync(outPath, 'utf8').trim().split('\n').map(JSON.parse);
if (oldLog.length !== newLog.length) throw new Error('event count changed in conversion');
for (let i = 0; i < oldLog.length; i++) {
  if (oldLog[i].level !== newLog[i].level || oldLog[i].msg !== newLog[i].msg || oldLog[i].orderId !== newLog[i].orderId) {
    throw new Error('an event changed in conversion');
  }
}
console.log('the converted service logged every event of the old stream with the same levels and messages');
console.log('exit 0');
