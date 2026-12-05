const { Worker, isMainThread, parentPort } = require('node:worker_threads');

if (!isMainThread) {
  parentPort.on('message', (tick) => {
    parentPort.postMessage(tick);
  });
} else {
  let received = 0;
  const worker = new Worker(__filename);
  worker.on('message', (tick) => {
    received += 1;
    if (received === 2) {
      worker.terminate().then(() => {
        console.log('received ' + received);
        console.log('terminated true');
      });
    } else {
      worker.postMessage(tick + 1);
    }
  });
  worker.postMessage(1);
}
