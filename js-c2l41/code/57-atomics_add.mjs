const view = new Int32Array(new SharedArrayBuffer(4));
console.log('before:', Atomics.load(view, 0));
Atomics.add(view, 0, 5);
Atomics.add(view, 0, 7);
Atomics.add(view, 0, 9);
console.log('after:', Atomics.load(view, 0));
