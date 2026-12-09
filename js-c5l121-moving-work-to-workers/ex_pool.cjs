const { Worker } = require('node:worker_threads');
const d = require('./tasks.json');
const workers = [];
const results = [];
let done = 0;
for (let i = 0; i < d.pool; i++) {
  const w = new Worker('./worker121.cjs', { workerData: { mode: 'serve' } });
  workers.push(w);
  w.on('message', (m) => {
    results.push(m.result);
    done++;
    if (done === d.tasks) {
      const checksum = results.reduce((a, b) => a + b, 0);
      console.log('tasks_done=' + done);
      console.log('workers=' + d.pool);
      console.log('checksum=' + checksum);
      workers.forEach((x) => x.terminate());
    }
  });
}
let sent = 0;
workers.forEach((w, i) => {
  w.on('online', () => {
    const take = i === 0 ? Math.ceil(d.tasks / d.pool) : Math.floor(d.tasks / d.pool);
    for (let k = 0; k < take; k++) { w.postMessage({ steps: d.steps }); sent++; }
  });
});
process.on('exit', () => { if (done !== d.tasks) console.log('incomplete=' + done); });
