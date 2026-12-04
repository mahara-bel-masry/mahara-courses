// المفتاح بيتبني من كل الباراميترات، مش من الأول بس
function memoAdd() {
  const cache = new Map();
  let hits = 0;
  let misses = 0;
  function add(a, b) {
    const key = a + ':' + b;
    if (cache.has(key)) { hits += 1; return cache.get(key); }
    misses += 1;
    const value = a + b;
    cache.set(key, value);
    return value;
  }
  return { add, stats: () => ({ hits, misses }) };
}

const m = memoAdd();
m.add(1, 2);
m.add(1, 3);
m.add(1, 2);
console.log(m.stats());
