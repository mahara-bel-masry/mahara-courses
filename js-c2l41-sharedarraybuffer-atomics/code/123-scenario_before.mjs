import { Worker } from 'node:worker_threads';

const code = `
const { parentPort, workerData } = require('node:worker_threads');
const box = workerData.box;
for (let i = 0; i < 1000; i += 1) box.value += 1;
parentPort.postMessage(box.value);
`;
const box = { value: 0 };
const workers = [0, 1, 2].map(() => new Worker(code, { eval: true, workerData: { box } }));
const counts = await Promise.all(workers.map((worker) => new Promise((resolve) => worker.once('message', resolve))));
console.log('worker counts:', counts.join(','));
console.log('sum in main:', counts.reduce((sum, value) => sum + value, 0));
console.log('main box:', box.value);
await Promise.all(workers.map((worker) => worker.terminate()));
