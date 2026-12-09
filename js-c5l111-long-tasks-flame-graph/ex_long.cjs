const p = require('./prof.cjs');
const rec = p.load();
const list = p.over(rec, 100);
console.log('threshold_ms=100');
console.log('frames_over=' + list.length);
list.forEach((f, i) => console.log('frame' + (i + 1) + '=' + f.name + ':' + p.totalOf(rec, f)));
console.log('top_frame=' + list[0].name);
