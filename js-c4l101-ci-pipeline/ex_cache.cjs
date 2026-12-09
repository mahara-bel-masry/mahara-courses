const key = 'deps-v1';
const store = new Map();
function get(k) { return store.has(k) ? 'hit' : 'miss'; }
function put(k) { store.set(k, true); }
const first = get(key); put(key);
const second = get(key);
const all = [first, second];
console.log('cache_first=' + first);
console.log('cache_second=' + second);
console.log('cache_hits=' + all.filter(x => x === 'hit').length);
console.log('cache_misses=' + all.filter(x => x === 'miss').length);
