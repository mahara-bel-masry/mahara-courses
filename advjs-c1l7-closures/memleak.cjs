const listeners = [];
function attach(id) {
  const payload = new Array(1000).fill(id);
  listeners.push(() => payload[0]);
}
for (let i = 0; i < 5; i++) attach(i);
console.log('listeners', listeners.length);
const cache = new Map();
function remember(key, value) {
  cache.set(key, value);
  return cache.size;
}
for (let i = 0; i < 5; i++) remember(i, new Array(100).fill(i));
console.log('cache', cache.size);
function bounded(limit) {
  const store = new Map();
  return (key, value) => {
    if (store.size >= limit) store.delete(store.keys().next().value);
    store.set(key, value);
    return store.size;
  };
}
const put = bounded(3);
console.log([1, 2, 3, 4, 5].map((i) => put(i, i)).join(','));
