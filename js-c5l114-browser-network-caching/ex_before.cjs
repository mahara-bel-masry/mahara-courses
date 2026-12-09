const c = require('./cache.cjs');
const rec = c.load();
const all = rec.assets;
console.log('assets_before=' + all.length);
console.log('requests_before=' + all.length);
console.log('kb_before=' + c.totalKb(all));
console.log('cache_hits_before=0');
console.log('load_before_ms=' + rec.before.load_ms);
