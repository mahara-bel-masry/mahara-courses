const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'l38-'));
const file = path.join(dir, 'big.txt');
fs.writeFileSync(file, Buffer.alloc(1024 * 1024, 97));
const rs = fs.createReadStream(file, { highWaterMark: 16384 });
let chunks = 0, bytes = 0, min = Infinity, max = 0;
rs.on('data', (c) => {
  chunks += 1;
  bytes += c.length;
  if (c.length < min) min = c.length;
  if (c.length > max) max = c.length;
});
rs.on('end', () => {
  console.log('chunks ' + chunks);
  console.log('bytes ' + bytes);
  console.log('min ' + min);
  console.log('max ' + max);
  fs.rmSync(dir, { recursive: true, force: true });
});
