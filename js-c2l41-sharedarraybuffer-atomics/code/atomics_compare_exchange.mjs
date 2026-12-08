const view = new Int32Array(new SharedArrayBuffer(4));
Atomics.store(view, 0, 5);
const first = Atomics.compareExchange(view, 0, 5, 8);
const second = Atomics.compareExchange(view, 0, 5, 11);
console.log('first old:', first);
console.log('second old:', second);
console.log('final:', Atomics.load(view, 0));
