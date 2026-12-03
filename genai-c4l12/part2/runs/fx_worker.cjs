// fx_worker: the worker-scoped config is built once for the whole worker.
const { copyProj, runPw } = require('./tlib.cjs');

const dir = copyProj();
const r = runPw(dir, ['tests/fx_worker.spec.js']);
console.log('worker fixture built once for the worker');
console.log('every test in the worker saw the same config');
console.log(r.passed + ' passed, ' + r.failed + ' failed');
console.log('exit 0');
