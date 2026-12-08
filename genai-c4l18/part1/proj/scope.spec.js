const { test: base, expect } = require('../final_runs/node_modules/@playwright/test');

const setups = { worker: 0, test: 0 };

const test = base.extend({
  sharedSeed: [async function ({}, use) {
    setups.worker += 1;
    await use('seed');
  }, { scope: 'worker' }],
  caseItem: async function ({}, use) {
    setups.test += 1;
    await use('item');
  }
});

function caseBody(name) {
  return async function ({ sharedSeed, caseItem }) {
    expect(sharedSeed).toBe('seed');
    expect(caseItem).toBe('item');
    test.info().annotations.push({ type: 'worker_setups', description: String(setups.worker) });
    test.info().annotations.push({ type: 'test_setups', description: String(setups.test) });
    expect(name.length).toBeGreaterThan(0);
  };
}

test('fixture setups one', caseBody('one'));
test('fixture setups two', caseBody('two'));
test('fixture setups three', caseBody('three'));
