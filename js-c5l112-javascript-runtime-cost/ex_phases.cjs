const p = require('./prof.cjs');
const rec = p.load();
console.log('phases=' + rec.phases.length);
console.log('parse_ms=' + p.phase(rec, 'parse').ms);
console.log('compile_ms=' + p.phase(rec, 'compile').ms);
console.log('execute_ms=' + p.phase(rec, 'execute').ms);
console.log('total_ms=' + p.totalMs(rec));
console.log('share_execute_pct=' + p.sharePct(rec, 'execute'));
