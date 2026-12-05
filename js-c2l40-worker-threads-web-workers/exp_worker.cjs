const { Worker, isMainThread, parentPort, workerData } = require('node:worker_threads');

if (!isMainThread) {
  let sum = 0;
  for (let i = 1; i <= workerData.limit; i++) sum += i * i;
  parentPort.postMessage(sum);
} else {
  const worker = new Worker(__filename, { workerData: { limit: 4 } });
  worker.on('message', (sum) => {
    console.log('values 4');
    console.log('sum ' + sum);
    console.log('worker true');
  });
}
