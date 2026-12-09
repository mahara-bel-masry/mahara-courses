const { keys, pct } = require('./project.cjs');
for (const k of keys) console.log(k + '_pct=' + pct(k));
