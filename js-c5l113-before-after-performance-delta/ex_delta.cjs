const p = require('./prof.cjs');
const rec = p.load();
const b = p.totalMs(p.beforeAll(rec)), a = p.totalMs(p.afterInitial(rec));
console.log('saving_ms=' + (b - a));
console.log('saving_pct=' + Math.round(((b - a) / b) * 100));
console.log('deferred_ms=' + p.totalMs(p.afterLazy(rec)));
console.log('kb_saving=' + (p.totalKb(p.beforeAll(rec)) - p.totalKb(p.afterInitial(rec))));
