const shared = new SharedArrayBuffer(16);
const view = new Int32Array(shared);
Atomics.store(view, 0, 1);
Atomics.store(view, 3, 4);
console.log('byteLength:', shared.byteLength);
console.log('length:', view.length);
console.log('slot 0:', Atomics.load(view, 0));
console.log('slot 3:', Atomics.load(view, 3));
