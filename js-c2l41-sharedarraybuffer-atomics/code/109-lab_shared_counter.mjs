import { Worker } from 'node:worker_threads';

const workerCount = 3;
const perWorker = 5000;
const shared = new SharedArrayBuffer(4);
const view = new Int32Array(shared);
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const view = new Int32Array(workerData.shared);
let mine = 0;
for (let i = 0; i < workerData.perWorker; i += 1) {
  Atomics.add(view, 0, 1);
  mine += 1;
}
parentPort.postMessage(mine);
`;
const workers = [];
for (let i = 0; i < workerCount; i += 1) {
  workers.push(new Worker(code, { eval: true, workerData: { shared, perWorker } }));
}
const counts = await Promise.all(workers.map((worker) => new Promise((resolve) => worker.once('message', resolve))));
console.log('total:', Atomics.load(view, 0));
counts.forEach((value, index) => console.log('worker ' + (index + 1) + ':', value));
console.log('expected:', workerCount * perWorker);
await Promise.all(workers.map((worker) => worker.terminate()));
