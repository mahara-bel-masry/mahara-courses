// Playwright config: real system Chrome, headless, serial and deterministic.
module.exports = {
  testDir: 'tests',
  timeout: 15000,
  workers: 1,
  retries: 0,
  reporter: [['line']],
  use: {
    channel: 'chrome',
    headless: true,
    viewport: { width: 1280, height: 720 }
  },
  expect: { timeout: 1000 }
};
