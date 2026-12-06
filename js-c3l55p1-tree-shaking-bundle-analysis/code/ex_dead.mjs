import { buildEntry, clean } from './tools/build-entry.mjs';

const withDead = buildEntry('deadon', "if (false) { console.log('dead-marker'); }\nconst n = 0;\nif (n) { console.log('zero-marker'); }\nconsole.log('entry-dead');\n");
const plain = buildEntry('deadoff', "console.log('entry-dead');\n");

console.log('dead block removed', !withDead.js.includes('dead-marker'));
console.log('zero block removed', !withDead.js.includes('zero-marker'));
console.log('bytes with dead code', withDead.bytes);
console.log('bytes plain', plain.bytes);
console.log('same bytes', withDead.bytes === plain.bytes);
clean(withDead.dir); clean(plain.dir);
