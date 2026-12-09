const { Worker } = require('node:worker_threads');
const d = require('./tasks.json');
const buf = new ArrayBuffer(d.copy_bytes);
console.log('main_bytes_before=' + buf.byteLength);
const w = new Worker('./worker121.cjs', { workerData: { mode: 'transfer', buf }, transferList: [buf] });
console.log('main_bytes_after=' + buf.byteLength);
w.on('message', (m) => { console.log('worker_bytes=' + m.bytes_in_worker); w.terminate(); });
