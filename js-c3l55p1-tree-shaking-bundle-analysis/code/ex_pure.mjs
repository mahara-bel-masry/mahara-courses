import { buildEntry, clean } from './tools/build-entry.mjs';

const pure = buildEntry('pure', "import { made } from './pure.js';\nconsole.log('entry-pure');\n");
const impure = buildEntry('impure', "import { made2 } from './impure.js';\nconsole.log('entry-impure');\n");

console.log('pure call dropped', !pure.js.includes('thing-marker'));
console.log('impure call kept', impure.js.includes('impure-marker'));
console.log('bytes pure', pure.bytes);
console.log('bytes impure', impure.bytes);
console.log('difference', impure.bytes - pure.bytes);
clean(pure.dir); clean(impure.dir);
