import cjs from './lib.cjs';
import { value } from './lib.mjs';
console.log('interop_default', cjs.value);
console.log('interop_named', value);
