// tr_inspect: record the same deterministic failure and open the trace zip
// to show what the viewer would list, straight from the saved file.
const fs = require('fs');
const path = require('path');
const { copyProj, addFile, runPw, zipNames } = require('./tlib.cjs');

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
addFile(dir, 'tests/tr_inspect.spec.js', SPEC);
runPw(dir, ['tests/tr_inspect.spec.js', '--trace', 'on']);
let found = '';
function walk(d) {
  for (const f of fs.readdirSync(d, { withFileTypes: true })) {
    const p = path.join(d, f.name);
    if (f.isDirectory()) walk(p);
    else if (f.name === 'trace.zip') found = p;
  }
}
walk(path.join(dir, 'test-results'));
for (const n of zipNames(found)) {
  // screenshot and source snapshot names carry per-run ids, so only the
  // stable entries are printed: the action logs and the page resources.
  if (/^\d-trace\./.test(n) || n === 'test.trace' || /\.(css|html)$/.test(n)) console.log('trace entry: ' + n);
}
console.log('exit 0');
