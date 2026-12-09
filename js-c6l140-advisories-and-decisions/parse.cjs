const adv = require('./advisories.json');
const inst = require('./installed.json');
const fields = require('./fields.json');
function ver(s) { return s.split('.').map(Number); }
function cmp(a, b) { const x = ver(a), y = ver(b); for (let i = 0; i < 3; i++) { if (x[i] !== y[i]) return x[i] < y[i] ? -1 : 1; } return 0; }
function affected(a) {
  const m = a.affected.match(/<\s*([0-9.]+)/);
  if (!m) return false;
  return cmp(inst[a.package], m[1]) < 0;
}
function missing(a) { return fields.filter(f => a[f] === undefined || a[f] === '').length; }
module.exports = { adv, inst, fields, affected, missing, cmp };
if (require.main === module) {
  const aff = adv.filter(affected).length;
  console.log('advisories=' + adv.length + ' affected=' + aff + ' not_affected=' + (adv.length - aff));
  console.log('fields_required=' + fields.length + ' fields_missing=' + adv.reduce((s, a) => s + (a.fixed === '' ? 1 : 0), 0));
}
