import { Worker } from 'node:worker_threads';

const view = new Int32Array(new SharedArrayBuffer(8));
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const view = new Int32Array(workerData.shared);
Atomics.store(view, 1, 1);
const result = Atomics.wait(view, 0, 0);
parentPort.postMessage(result);
`;
const worker = new Worker(code, { eval: true, workerData: { shared: view.buffer } });
const pending = new Promise((resolve) => worker.once('message', resolve));
await new Promise((resolve) => setTimeout(resolve, 50));
console.log('ready flag:', Atomics.load(view, 1));
const woke = Atomics.notify(view, 0, 1);
const result = await pending;
console.log('notify returned:', woke);
console.log('wait result:', result);
await worker.terminate();
