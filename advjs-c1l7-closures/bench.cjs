function plain(x) { return x + 1; }
function makeAdder(start) { return (x) => x + start; }
function heavy(n) { let s = 0; for (let i = 0; i < n * 5000; i++) s += i % 7; return s; }
function makeMemo() {
  const store = new Map();
  return (n) => {
    if (store.has(n)) return store.get(n);
    const value = heavy(n);
    store.set(n, value);
    return value;
  };
}
function bench(label, fn, rounds) {
  fn(1);
  let total = 0;
  const heap0 = process.memoryUsage().heapUsed;
  const t0 = process.hrtime.bigint();
  for (let r = 0; r < 10; r++) {
    for (let i = 0; i < rounds; i++) total += fn(i);
  }
  const t1 = process.hrtime.bigint();
  const heap1 = process.memoryUsage().heapUsed;
  const ms = Number(t1 - t0) / 1e6 / 10;
  console.log(label, ms.toFixed(2) + ' ms', 'heap', Math.round((heap1 - heap0) / 1024) + ' KB');
  return total;
}
bench('plain', plain, 200000);
bench('closure', makeAdder(1), 200000);
bench('heavy', heavy, 40);
bench('memo', makeMemo(), 40);
