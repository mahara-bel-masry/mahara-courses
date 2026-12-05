const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { Readable } = require('node:stream');
(async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'l38-'));
  const file = path.join(dir, 'big.txt');
  fs.writeFileSync(file, Buffer.alloc(1024 * 1024, 97));
  let calls = 0;
  const sizes = [];
  const t = new TransformStream({
    transform(chunk, ctrl) {
      calls += 1;
      sizes.push(chunk.length);
      ctrl.enqueue(chunk);
    },
  });
  const src = Readable.toWeb(fs.createReadStream(file, { highWaterMark: 16384 }));
  const reader = src.pipeThrough(t).getReader();
  let chunks = 0, bytes = 0;
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    chunks += 1;
    bytes += value.length;
  }
  console.log('transform calls ' + calls);
  console.log('chunks ' + chunks);
  console.log('bytes ' + bytes);
  console.log('first size ' + sizes[0]);
  fs.rmSync(dir, { recursive: true, force: true });
})();
