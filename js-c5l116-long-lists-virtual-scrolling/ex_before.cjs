const l = require('./list.cjs');
const rec = l.load();
console.log('rows_before=' + rec.total_rows);
console.log('nodes_before=' + rec.before.nodes);
console.log('paint_ms_before=' + rec.before.paint_ms);
console.log('memory_mb_before=' + rec.before.memory_mb);
console.log('visible_rows=' + l.visibleCount(rec));
