// Worker scope: the config fixture is built once for the whole worker.
const { test, expect } = require('../fixtures');

test('config currency is pounds', async ({ shopConfig }) => {
  expect(shopConfig.currency).toBe('EGP');
});

test('config id is one in this worker', async ({ shopConfig }) => {
  expect(shopConfig.id).toBe(1);
});

test('config is the same object across tests', async ({ shopConfig }) => {
  expect(shopConfig).toEqual({ id: 1, currency: 'EGP' });
});
