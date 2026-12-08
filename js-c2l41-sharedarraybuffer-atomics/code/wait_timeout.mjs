import { Worker } from 'node:worker_threads';

const view = new Int32Array(new SharedArrayBuffer(4));
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const view = new Int32Array(workerData.shared);
const result = Atomics.wait(view, 0, 0, 20);
parentPort.postMessage(result);
`;
const worker = new Worker(code, { eval: true, workerData: { shared: view.buffer } });
const result = await new Promise((resolve) => worker.once('message', resolve));
console.log('wait result:', result);
console.log('value after wait:', Atomics.load(view, 0));
await worker.terminate();
