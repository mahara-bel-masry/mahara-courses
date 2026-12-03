// exp_shared: recorded mistake three. A fixture that returns one module
// object lets an earlier test's mutation leak into the next test.
const { copyProj, addFile, runPw } = require('./tlib.cjs');

const SPEC = `
const base = require('@playwright/test');

const sharedBag = { rows: [] };
const test = base.test.extend({
  bag: async ({}, use) => { await use(sharedBag); },
});

test('first test pushes a row', async ({ bag }) => {
  bag.rows.push('extra');
  base.expect(bag.rows).toHaveLength(1);
});

test('second test expects an empty bag', async ({ bag }) => {
  base.expect(bag.rows).toHaveLength(0);
});
`;
const dir = copyProj();
addFile(dir, 'tests/exp_shared.spec.js', SPEC);
const r = runPw(dir, ['tests/exp_shared.spec.js']);
console.log('failing the shared fixture kept the mutation from the previous test');
console.log(r.failed + ' failed, ' + r.passed + ' passed');
console.log('the fix is a fixture that builds a fresh one per test');
console.log('exit 0');
