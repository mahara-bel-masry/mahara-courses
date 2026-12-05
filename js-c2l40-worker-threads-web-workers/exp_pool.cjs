const { Worker, isMainThread, parentPort, workerData } = require('node:worker_threads');

if (!isMainThread) {
  parentPort.on('message', (n) => {
    parentPort.postMessage(n * n);
  });
} else {
  const tasks = [2, 3, 4, 5];
  const size = 2;
  const workers = [];
  let sum = 0;
  let done = 0;
  for (let i = 0; i < size; i++) workers.push(new Worker(__filename));
  const onMsg = (value) => {
    sum += value;
    done += 1;
    if (done === tasks.length) {
      console.log('workers ' + workers.length);
      console.log('tasks ' + tasks.length);
      console.log('sum ' + sum);
      workers.forEach((w) => w.terminate());
    }
  };
  workers.forEach((w) => w.on('message', onMsg));
  tasks.forEach((t, i) => workers[i % size].postMessage(t));
}
