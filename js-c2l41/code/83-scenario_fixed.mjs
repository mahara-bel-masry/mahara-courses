import { Worker } from 'node:worker_threads';

const shared = new SharedArrayBuffer(4);
const view = new Int32Array(shared);
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const view = new Int32Array(workerData.shared);
for (let i = 0; i < 1000; i += 1) Atomics.add(view, 0, 1);
parentPort.postMessage('done');
`;
const workers = [0, 1, 2].map(() => new Worker(code, { eval: true, workerData: { shared } }));
await Promise.all(workers.map((worker) => new Promise((resolve) => worker.once('message', resolve))));
console.log('shared total:', Atomics.load(view, 0));
console.log('workers:', workers.length);
await Promise.all(workers.map((worker) => worker.terminate()));
