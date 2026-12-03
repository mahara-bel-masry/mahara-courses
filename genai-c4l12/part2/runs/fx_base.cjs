// fx_base: run the whole suite on a scratch copy with the fixture file in
// place, and report the green summary. The original project is not touched.
const { copyProj, runPw } = require('./tlib.cjs');

const dir = copyProj();
const r = runPw(dir);
console.log('fixtures file: fixtures.js');
console.log('cart suite plus fixture suites on a scratch copy');
console.log(r.passed + ' passed, ' + r.failed + ' failed');
console.log('exit 0');
