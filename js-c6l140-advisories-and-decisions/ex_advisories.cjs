const p = require('./parse.cjs');
const aff = p.adv.filter(p.affected).length;
console.log('advisories=' + p.adv.length + ' affected=' + aff + ' not_affected=' + (p.adv.length - aff));
