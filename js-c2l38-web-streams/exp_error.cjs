const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { Readable } = require('node:stream');
(async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'l38-'));
  const missing = path.join(dir, 'nope.txt');
  const web = Readable.toWeb(fs.createReadStream(missing));
  const reader = web.getReader();
  try {
    await reader.read();
    console.log('read ok');
  } catch (e) {
    console.log('error ' + e.name);
    console.log('code ' + e.code);
  }
  console.log('locked ' + web.locked);
  try {
    await reader.read();
    console.log('second read ok');
  } catch (e) {
    console.log('second error ' + e.name);
    console.log('second code ' + e.code);
  }
  fs.rmSync(dir, { recursive: true, force: true });
})();
