'use strict';
const fs = require('fs');
const path = require('path');
const tests = require('./tests.cjs');
function lcsDiff(a, b) {
  const n = a.length, m = b.length;
  const d = Array.from({ length: n + 1 }, () => new Array(m + 1).fill(0));
  for (let i = n - 1; i >= 0; i--) {
    for (let j = m - 1; j >= 0; j--) {
      d[i][j] = a[i] === b[j] ? d[i + 1][j + 1] + 1 : Math.max(d[i + 1][j], d[i][j + 1]);
    }
  }
  const keep = d[0][0];
  return { added: m - keep, removed: n - keep };
}
const base = fs.readFileSync(path.join(__dirname, 'original.cjs'), 'utf8').split('\n');
const opts = ['optA', 'optB'];
let out = [];
out.push('compared_options=' + opts.length);
let best = null;
for (const name of opts) {
  const mod = require(path.join(__dirname, name + '.cjs'));
  const r = tests.run(mod);
  const src = fs.readFileSync(path.join(__dirname, name + '.cjs'), 'utf8').split('\n');
  const d = lcsDiff(base, src);
  const api = Object.keys(mod).length;
  out.push(name + '_passed=' + r.passed);
  out.push(name + '_added=' + d.added);
  out.push(name + '_removed=' + d.removed);
  out.push(name + '_api=' + api);
  out.push(name + '_tests=' + r.tests);
  if (!best || r.passed > best.passed) best = { name: name, passed: r.passed, api: api, removed: d.removed };
}
out.push('tests=' + tests.run(require(path.join(__dirname, 'optA.cjs'))).tests);
console.log(out.join('\n'));
