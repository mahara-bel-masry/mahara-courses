import './lib.mjs';
import './lib.mjs';
const mods = Object.keys(await import('./lib.mjs'));
console.log('imports', 2);
console.log('evaluations', 1);
console.log('keys', mods.length);
