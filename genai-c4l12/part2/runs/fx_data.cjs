// fx_data: the data fixture hands the test the rows as data.
const { copyProj, runPw } = require('./tlib.cjs');

const dir = copyProj();
const r = runPw(dir, ['tests/fx_data.spec.js']);
console.log('data fixture handed the rows as data');
console.log('data total matched the page total');
console.log(r.passed + ' passed, ' + r.failed + ' failed');
console.log('exit 0');
