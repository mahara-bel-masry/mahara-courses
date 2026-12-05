const { Worker, isMainThread, parentPort, workerData } = require('node:worker_threads');

const LIMIT = 20000;
const sumSquares = (n) => {
  let s = 0;
  for (let i = 1; i <= n; i++) s += i * i;
  return s;
};

if (!isMainThread) {
  parentPort.postMessage(sumSquares(workerData.limit));
} else {
  const mainSum = sumSquares(LIMIT);
  const worker = new Worker(__filename, { workerData: { limit: LIMIT } });
  worker.on('message', (workerSum) => {
    console.log('limit ' + LIMIT);
    console.log('main ' + mainSum);
    console.log('worker ' + workerSum);
    console.log('equal ' + (mainSum === workerSum));
  });
}
