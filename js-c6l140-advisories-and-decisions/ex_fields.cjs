const p = require('./parse.cjs');
const miss = p.adv.filter(a => p.missing(a) > 0).length;
console.log('fields_required=' + p.fields.length + ' fields_missing=' + miss);
