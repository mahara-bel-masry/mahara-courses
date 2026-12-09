const { parentPort, workerData } = require('node:worker_threads');
function compute(steps) { let s = 0; for (let i = 1; i <= steps; i++) s += i * i; return s; }
const mode = workerData && workerData.mode;
if (mode === 'transfer') {
  parentPort.postMessage({ bytes_in_worker: workerData.buf.byteLength });
} else if (mode === 'serve') {
  parentPort.on('message', (m) => { parentPort.postMessage({ result: compute(m.steps), steps: m.steps }); });
} else {
  parentPort.postMessage({ result: compute(workerData.steps), steps: workerData.steps });
}
