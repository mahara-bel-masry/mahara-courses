const { Worker } = require('node:worker_threads');
const d = require('./tasks.json');
const w = new Worker('./worker121.cjs', { workerData: { mode: 'compute', steps: d.steps } });
let messages = 0;
w.on('message', (m) => {
  messages++;
  console.log('result=' + m.result);
  console.log('steps=' + m.steps);
  console.log('messages=' + messages);
  w.terminate();
});
