// tr_record: record a trace for a failing test. The test fails the same way
// every run, and the trace file is the evidence left behind for the viewer.
const fs = require('fs');
const path = require('path');
const { copyProj, addFile, runPw } = require('./tlib.cjs');

const SPEC = `
const { test, expect } = require('@playwright/test');
const path = require('path');
const { pathToFileURL } = require('url');

test('wrong expectation for the trace', async ({ page }) => {
  await page.goto(pathToFileURL(path.join(__dirname, '..', 'site', 'cart.html')).href);
  await expect(page.locator('#cart li')).toHaveCount(99);
});
`;
const dir = copyProj();
addFile(dir, 'tests/tr_record.spec.js', SPEC);
const r = runPw(dir, ['tests/tr_record.spec.js', '--trace', 'on']);
let found = '';
function walk(d) {
  for (const f of fs.readdirSync(d, { withFileTypes: true })) {
    const p = path.join(d, f.name);
    if (f.isDirectory()) walk(p);
    else if (f.name === 'trace.zip') found = p;
  }
}
walk(path.join(dir, 'test-results'));
console.log('the test failed the same way it always does');
console.log(r.failed + ' failed, ' + r.passed + ' passed');
console.log('trace saved: ' + (found ? 'yes' : 'no'));
console.log('exit 0');
