import { Worker } from 'node:worker_threads';

const copyBuffer = new ArrayBuffer(4);
const sharedBuffer = new SharedArrayBuffer(4);
const copyView = new Int32Array(copyBuffer);
const sharedView = new Int32Array(sharedBuffer);
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const copyView = new Int32Array(workerData.copy);
const sharedView = new Int32Array(workerData.shared);
copyView[0] = 7;
Atomics.store(sharedView, 0, 7);
parentPort.postMessage('wrote');
`;
const worker = new Worker(code, { eval: true, workerData: { copy: copyBuffer, shared: sharedBuffer } });
await new Promise((resolve) => worker.once('message', resolve));
console.log('copy in main:', copyView[0]);
console.log('shared in main:', Atomics.load(sharedView, 0));
await worker.terminate();
