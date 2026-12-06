import { buildEntry, clean } from './tools/build-entry.mjs';

const a = buildEntry('sidea', "import './side.js';\nconsole.log('entry-a');\n");
const b = buildEntry('sideb', "import { sideValue } from './side.js';\nconsole.log('entry-b');\n");
const c = buildEntry('sidec', "import { sub } from './lib/math.js';\nconsole.log('entry-c');\n");

console.log('side effect import kept', a.js.includes('side-marker'));
console.log('unused export keeps effect', b.js.includes('side-marker'));
console.log('pure module dropped', !c.js.includes('sub-marker'));
console.log('bytes with effect', a.bytes);
console.log('bytes without effect', c.bytes);
clean(a.dir); clean(b.dir); clean(c.dir);
