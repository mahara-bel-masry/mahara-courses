const view = new Int32Array(new SharedArrayBuffer(4));
const order = [];
setImmediate(() => order.push('immediate'));
const result = Atomics.wait(view, 0, 0, 20);
order.push('after wait');
await new Promise((resolve) => setImmediate(resolve));
console.log('wait result:', result);
console.log('order:', order.join(','));
