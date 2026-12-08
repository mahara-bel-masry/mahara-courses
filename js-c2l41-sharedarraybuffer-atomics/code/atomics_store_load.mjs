const view = new Int32Array(new SharedArrayBuffer(8));
Atomics.store(view, 1, 42);
console.log('slot 0:', Atomics.load(view, 0));
console.log('slot 1:', Atomics.load(view, 1));
