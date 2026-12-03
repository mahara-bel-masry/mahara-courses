// rt_retry: a marked test fails its first attempt and passes on the retry,
// deterministically, because the marker lives in the fresh scratch copy.
const fs = require('fs');
const path = require('path');
const { copyProj, addFile, runPw } = require('./tlib.cjs');

const SPEC = `
const { test, expect } = require('@playwright/test');
const fs = require('fs');
const path = require('path');

test('flaky by marker: fails once then passes', async () => {
  const marker = path.join(__dirname, 'marker.txt');
  if (!fs.existsSync(marker)) {
    fs.writeFileSync(marker, 'seen');
    expect(true).toBe(false);
  }
});
`;
const dir = copyProj();
addFile(dir, 'tests/rt_marker.spec.js', SPEC);
const r = runPw(dir, ['tests/rt_marker.spec.js', '--retries=2']);
console.log('first attempt failed by the marker');
console.log('the retry found the marker and passed');
console.log(r.flaky + ' flaky, ' + r.failed + ' failed');
console.log('exit 0');
