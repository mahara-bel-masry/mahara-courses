const view = new Int32Array(new SharedArrayBuffer(4));
Atomics.store(view, 0, 3);
const old = Atomics.exchange(view, 0, 9);
console.log('old value:', old);
console.log('new value:', Atomics.load(view, 0));
