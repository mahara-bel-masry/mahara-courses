import { counter, bump } from './lib.mjs';
console.log('before', counter);
bump();
console.log('after', counter);
