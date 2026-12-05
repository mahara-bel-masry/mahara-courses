const store = new Map();
let hit = 0, miss = 0;
function call(key) {
  if (store.has(key)) { hit++; return store.get(key); }
  miss++;
  const v = { body: 'payload' };
  store.set(key, v);
  return v;
}
const a = call('k');
const b = call('k');
console.log('hit', hit);
console.log('miss', miss);
console.log('same_body', a === b);
