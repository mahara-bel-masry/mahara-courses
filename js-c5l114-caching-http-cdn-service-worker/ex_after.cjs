const c = require('./cache.cjs');
const rec = c.load();
const net = c.networkList(rec), hit = c.cachedList(rec);
console.log('requests_after=' + rec.assets.length);
console.log('network_after=' + net.length);
console.log('cache_hits_after=' + hit.length);
console.log('kb_after=' + c.totalKb(net));
console.log('kb_saved=' + c.totalKb(hit));
console.log('load_after_ms=' + rec.after.load_ms);
