const p = require('./prof.cjs');
const rec = p.load();
const ini = p.afterInitial(rec), laz = p.afterLazy(rec);
console.log('chunks_after=' + rec.after.chunks);
console.log('initial_kb=' + p.totalKb(ini));
console.log('lazy_kb=' + p.totalKb(laz));
console.log('first_load_after=' + p.totalMs(ini));
console.log('lazy_load_ms=' + p.totalMs(laz));
