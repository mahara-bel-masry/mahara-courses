import { Worker } from 'node:worker_threads';

const shared = new SharedArrayBuffer(4);
const view = new Int32Array(shared);
console.log('before:', shared.byteLength, Atomics.load(view, 0));
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const view = new Int32Array(workerData.shared);
Atomics.store(view, 0, 9);
parentPort.postMessage('done');
`;
const worker = new Worker(code, { eval: true, workerData: { shared } });
await new Promise((resolve) => worker.once('message', resolve));
console.log('after:', shared.byteLength, Atomics.load(view, 0));
await worker.terminate();
