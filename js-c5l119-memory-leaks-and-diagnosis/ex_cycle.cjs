const h = require('./heap.cjs');
const rec = h.load();
const cyc = h.makeCycle(rec.cycle_size);
const before = h.mark(cyc, [1]).size;
const after = h.mark(cyc, []).size;
console.log('cycle_size=' + rec.cycle_size);
console.log('cycle_live_before=' + before);
console.log('cycle_live_after=' + after);
