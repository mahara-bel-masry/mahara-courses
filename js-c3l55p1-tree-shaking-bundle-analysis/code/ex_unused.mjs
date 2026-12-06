import { buildEntry, clean } from './tools/build-entry.mjs';

const one = buildEntry('one', "import { add } from './lib/math.js';\nconsole.log(add(1, 2));\n");
const both = buildEntry('both', "import { add, sub } from './lib/math.js';\nconsole.log(add(1, 2), sub(3, 1));\n");

console.log('bytes one export', one.bytes);
console.log('bytes two exports', both.bytes);
console.log('difference', both.bytes - one.bytes);
console.log('sub marker in one', one.js.includes('sub-marker'));
console.log('sub marker in both', both.js.includes('sub-marker'));
clean(one.dir); clean(both.dir);
