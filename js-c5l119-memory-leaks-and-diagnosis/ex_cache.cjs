const h = require('./heap.cjs');
const rec = h.load();
const cache = new Map();
for (let i = 1; i <= rec.cache_inserts; i++) {
  if (cache.size >= rec.cache_limit) {
    const oldest = cache.keys().next().value;
    cache.delete(oldest);
  }
  cache.set(i, { id: i });
}
console.log('cache_limit=' + rec.cache_limit);
console.log('cache_inserts=' + rec.cache_inserts);
console.log('cache_retained=' + cache.size);
console.log('cache_evicted=' + (rec.cache_inserts - cache.size));
