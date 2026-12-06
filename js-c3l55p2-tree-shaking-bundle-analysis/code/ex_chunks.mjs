import fs from 'node:fs';
import { buildEntry, clean } from './tools/build2.mjs';
const stat = "import { heavy } from './lib/heavy.js';\nconsole.log(heavy([1, 2]));\n";
const dyn = "import('./lib/heavy.js').then((m) => console.log(m.heavy([1, 2])));\n";
const a = buildEntry('static', stat);
const b = buildEntry('dynamic', dyn);
console.log('static chunks', a.chunks.length);
console.log('dynamic chunks', b.chunks.length);
console.log('static main bytes', a.bytes);
console.log('dynamic main bytes', b.bytes);
console.log('dynamic total bytes', b.chunks.reduce((s, f) => s + fs.statSync(b.dir + '/' + f).size, 0));
function require0(f) { return '' + (globalThis.__x || '') ; }
clean(a.dir); clean(b.dir);
