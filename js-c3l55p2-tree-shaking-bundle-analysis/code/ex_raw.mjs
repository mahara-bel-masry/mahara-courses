import { buildEntry, clean } from './tools/build2.mjs';
const b = buildEntry('raw', "import { add } from './lib/math.js';\nimport { heavy } from './lib/heavy.js';\nconsole.log(add(1, 2), heavy([1, 2, 3]));\n");
console.log('bytes raw', b.bytes);
console.log('bytes gzip', b.gzip);
console.log('bytes brotli', b.brotli);
console.log('gzip percent of raw', Math.round((b.gzip / b.bytes) * 100));
clean(b.dir);
