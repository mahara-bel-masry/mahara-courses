import { buildEntry, clean } from './tools/build-entry.mjs';

const r = buildEntry('barrel', "import { add } from './barrel.js';\nconsole.log(add(4, 5));\n");

console.log('bytes', r.bytes);
console.log('sub kept', r.js.includes('sub-marker'));
console.log('pad kept', r.js.includes('pad-marker'));
console.log('heavy kept', r.js.includes('heavy-marker'));
console.log('one function only', r.js.split('function').length - 1);
clean(r.dir);
