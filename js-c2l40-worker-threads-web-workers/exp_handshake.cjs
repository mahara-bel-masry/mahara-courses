const { Worker, isMainThread, parentPort } = require('node:worker_threads');

if (!isMainThread) {
  parentPort.on('message', (index) => {
    parentPort.postMessage(index * 10);
  });
} else {
  const rounds = 3;
  let done = 0;
  let last = 0;
  const worker = new Worker(__filename);
  const step = (index) => {
    if (index > rounds) {
      console.log('rounds ' + done);
      console.log('last ' + last);
      return worker.terminate();
    }
    worker.postMessage(index);
  };
  worker.on('message', (value) => {
    done += 1;
    last = value / 10;
    step(done + 1);
  });
  step(1);
}
