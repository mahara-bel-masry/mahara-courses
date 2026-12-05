const { Worker, isMainThread } = require('node:worker_threads');

if (!isMainThread) {
  throw new Error('boom');
} else {
  let received = 0;
  const worker = new Worker(__filename);
  worker.on('message', () => { received += 1; });
  worker.on('error', (err) => {
    console.log('name ' + err.name);
    console.log('message ' + err.message);
    console.log('received ' + received);
  });
  worker.on('exit', (code) => {
    console.log('exit ' + code);
  });
}
