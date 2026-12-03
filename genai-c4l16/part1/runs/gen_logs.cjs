'use strict';
// run the fixed order stream twice: once through the prose logger,
// once through the structured logger, and keep both logs on disk
const fs = require('fs');
const path = require('path');
const traffic = require('./proj_shop/traffic.js');
const shop = require('./proj_shop/shop.js');
const { makeLogger } = require('./log_lib.cjs');
const { makeProse } = require('./prose_lib.cjs');

const prosePath = path.join(__dirname, 'logs', 'prose.log');
const structPath = path.join(__dirname, 'logs', 'struct.log');
const proseBuf = [];
const structBuf = [];
shop.run(makeProse({ write: function (s) { proseBuf.push(s); } }, 'shop'), traffic);
shop.run(makeLogger({ write: function (s) { structBuf.push(s); } }, 'shop'), traffic);
fs.writeFileSync(prosePath, proseBuf.join(''));
fs.writeFileSync(structPath, structBuf.join(''));

// the claim is only printed after it is verified on the files just written
const prose = fs.readFileSync(prosePath, 'utf8').trim().split('\n');
const struct = fs.readFileSync(structPath, 'utf8').trim().split('\n');
const proseReceived = prose.filter(function (l) { return l.indexOf('order received') !== -1; }).length;
const structReceived = struct.filter(function (l) { return JSON.parse(l).msg === 'order received'; }).length;
if (proseReceived !== traffic.length || structReceived !== traffic.length) {
  throw new Error('the two logs did not come from the same stream');
}
console.log('the two logs came from the same fixed order stream');
console.log('exit 0');
