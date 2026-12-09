const p = require('./prof.cjs');
const rec = p.load();
console.log('modules=' + rec.modules.length);
console.log('total_kb=' + p.totalKb(rec));
console.log('biggest=' + p.biggest(rec).name);
console.log('biggest_kb=' + p.biggest(rec).kb);
console.log('costliest=' + p.costliest(rec).name);
console.log('costliest_total_ms=' + p.moduleTotal(p.costliest(rec)));
