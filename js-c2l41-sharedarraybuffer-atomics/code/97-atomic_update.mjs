import { Worker } from 'node:worker_threads';

const view = new Int32Array(new SharedArrayBuffer(8));
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const view = new Int32Array(workerData.shared);
Atomics.load(view, 0);
parentPort.postMessage('read');
Atomics.wait(view, 1, 0);
Atomics.add(view, 0, 1);
parentPort.postMessage('wrote');
`;
const workers = [
  new Worker(code, { eval: true, workerData: { shared: view.buffer } }),
  new Worker(code, { eval: true, workerData: { shared: view.buffer } }),
];
let reads = 0;
let writes = 0;
let onReads;
let onWrites;
const bothRead = new Promise((resolve) => { onReads = resolve; });
const bothWrote = new Promise((resolve) => { onWrites = resolve; });
for (const worker of workers) {
  worker.on('message', (value) => {
    if (value === 'read') {
      reads += 1;
      if (reads === 2) onReads();
    }
    if (value === 'wrote') {
      writes += 1;
      if (writes === 2) onWrites();
    }
  });
}
await bothRead;
Atomics.store(view, 1, 1);
Atomics.notify(view, 1, 2);
await bothWrote;
console.log('counter:', Atomics.load(view, 0));
console.log('expected:', 2);
await Promise.all(workers.map((worker) => worker.terminate()));
