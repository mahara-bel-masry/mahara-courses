const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { Readable } = require('node:stream');
(async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'l38-'));
  const file = path.join(dir, 'big.txt');
  fs.writeFileSync(file, Buffer.alloc(1024 * 1024, 97));
  const rs = fs.createReadStream(file, { highWaterMark: 16384 });
  const web = Readable.toWeb(rs);
  const reader = web.getReader();
  let chunks = 0, bytes = 0;
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    chunks += 1;
    bytes += value.length;
  }
  console.log('chunks ' + chunks);
  console.log('bytes ' + bytes);
  console.log('locked ' + web.locked);
  reader.releaseLock();
  console.log('locked after release ' + web.locked);
  fs.rmSync(dir, { recursive: true, force: true });
})();
