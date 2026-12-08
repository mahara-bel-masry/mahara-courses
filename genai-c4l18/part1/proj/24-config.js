module.exports = {
  testDir: '.',
  testMatch: '*.spec.js',
  timeout: 15000,
  retries: 0,
  workers: 1,
  reporter: [['json', { outputFile: '../.reports/report.json' }]],
  outputDir: '../.reports/out',
  use: {
    baseURL: 'http://127.0.0.1:8124',
    headless: true,
    channel: 'chrome',
    trace: 'retain-on-failure'
  },
  projects: [
    { name: 'wide', use: { viewport: { width: 1264, height: 720 } } }
  ],
  webServer: {
    command: 'node server.js 8124',
    url: 'http://127.0.0.1:8124/',
    cwd: __dirname,
    timeout: 20000,
    reuseExistingServer: false
  }
};
