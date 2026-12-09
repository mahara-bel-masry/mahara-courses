const c = require('./cache.cjs');
const rec = c.load();
console.log('precached_sw=' + rec.assets.length);
console.log('network_sw=0');
console.log('kb_sw=0');
console.log('load_sw_ms=' + rec.sw.load_ms);
