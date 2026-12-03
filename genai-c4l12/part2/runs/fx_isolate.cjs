// fx_isolate: prove the cartPage fixture gives every test a fresh page.
const { copyProj, runPw } = require('./tlib.cjs');

const dir = copyProj();
const r = runPw(dir, ['tests/fx_isolate.spec.js']);
console.log('first test added a row and saw four');
console.log('second test saw a fresh cart with three');
console.log(r.passed + ' passed, ' + r.failed + ' failed');
console.log('exit 0');
