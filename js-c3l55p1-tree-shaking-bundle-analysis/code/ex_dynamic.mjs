import { buildEntry, clean } from './tools/build-entry.mjs';
import fs from 'node:fs';

const r = buildEntry('dynamic', "const m = await import('./lazy.js');\nconsole.log('entry-dynamic', m.lazyLoad());\n");
const files = fs.readdirSync(r.dir);
const lazy = files.find((f) => f !== 'bundle.js' && f.endsWith('.js'));
const lazyText = lazy ? fs.readFileSync(`${r.dir}/${lazy}`, 'utf8') : '';

console.log('files in output', files.length);
console.log('separate chunk', Boolean(lazy));
console.log('marker in main', r.js.includes('lazy-marker'));
console.log('marker in chunk', lazyText.includes('lazy-marker'));
console.log('chunk bytes', Buffer.byteLength(lazyText));
clean(r.dir);
