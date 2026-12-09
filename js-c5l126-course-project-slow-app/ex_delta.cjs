const { keys, delta } = require('./project.cjs');
console.log('metrics=' + keys.length);
for (const k of keys) console.log(k + '_delta=' + delta(k));
