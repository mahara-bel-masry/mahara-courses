'use strict';
const fs = require('node:fs');
const path = require('node:path');
const src = fs.readFileSync(path.join(path.dirname(__filename), 'cart.js'), 'utf8');
const checks = {
  var_used: /\bvar\b/.test(src),
  magic_number: /\b0\.14\b|\brate\b(?!\s*=)/.test(src) === false,
  default_param: /rate\s*=\s*/.test(src),
  reduce_used: /\.reduce\(/.test(src),
  map_used: /\.map\(/.test(src),
  mutation: /for \(var i/.test(src),
};
const keys = Object.keys(checks);
const hit = keys.filter((k) => checks[k]);
console.log(`checks=${keys.length}`);
console.log(`hit=${hit.length}`);
console.log(`hit_list=${hit.join(',')}`);
for (const k of keys) console.log(`check_${k}=${checks[k]}`);
