'use strict';
const RE = /^v?(\d+)\.(\d+)\.(\d+)(?:-([0-9A-Za-z.-]+))?$/;
function parse(v) {
  const m = RE.exec(String(v).trim());
  if (!m) throw new Error('bad version ' + v);
  return { major: +m[1], minor: +m[2], patch: +m[3], pre: m[4] || null };
}
function format(o) {
  return o.major + '.' + o.minor + '.' + o.patch + (o.pre ? '-' + o.pre : '');
}
function comparePre(a, b) {
  if (a === b) return 0;
  if (a === null) return 1;
  if (b === null) return -1;
  const as = a.split('.'), bs = b.split('.');
  for (let i = 0; i < Math.max(as.length, bs.length); i++) {
    if (as[i] === undefined) return -1;
    if (bs[i] === undefined) return 1;
    const an = /^\d+$/.test(as[i]), bn = /^\d+$/.test(bs[i]);
    if (an && bn) { if (+as[i] !== +bs[i]) return +as[i] < +bs[i] ? -1 : 1; continue; }
    if (an !== bn) return an ? -1 : 1;
    if (as[i] !== bs[i]) return as[i] < bs[i] ? -1 : 1;
  }
  return 0;
}
function compare(a, b) {
  const x = typeof a === 'string' ? parse(a) : a, y = typeof b === 'string' ? parse(b) : b;
  for (const k of ['major', 'minor', 'patch']) {
    if (x[k] !== y[k]) return x[k] < y[k] ? -1 : 1;
  }
  return comparePre(x.pre, y.pre);
}
function bump(v, type) {
  const o = parse(v);
  o.pre = null;
  if (type === 'major') { o.major += 1; o.minor = 0; o.patch = 0; }
  else if (type === 'minor') { o.minor += 1; o.patch = 0; }
  else if (type === 'patch') { o.patch += 1; }
  else throw new Error('bad bump ' + type);
  return format(o);
}
function prerelease(v, n) {
  const o = parse(v);
  o.pre = 'rc.' + n;
  return format(o);
}
module.exports = { parse, format, compare, bump, prerelease };
