'use strict';
const s = require('./semver.cjs');
const pairs = [['1.10.0', '1.9.0'], ['2.0.0', '2.0.0'], ['1.0.0-rc.1', '1.0.0'], ['1.0.0-rc.2', '1.0.0-rc.1']];
let gt = 0, eq = 0, lt = 0;
for (const [a, b] of pairs) {
  const c = s.compare(a, b);
  if (c > 0) gt++; else if (c === 0) eq++; else lt++;
}
console.log('pairs=' + pairs.length);
console.log('greater=' + gt);
console.log('equal=' + eq);
console.log('less=' + lt);
console.log('prerelease_lt_release=' + (s.compare('1.0.0-rc.1', '1.0.0') < 0));
