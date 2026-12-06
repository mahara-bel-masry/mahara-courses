import { clamp } from '../project/src/index.js';
console.log('inside:', clamp(5, 1, 10));
console.log('below:', clamp(-2, 1, 10));
console.log('above:', clamp(42, 1, 10));
console.log('equal min:', clamp(1, 1, 10));
console.log('equal max:', clamp(10, 1, 10));
console.log('fraction:', clamp(0.5, 0.25, 0.75));
console.log('nan:', clamp(NaN, 1, 10));
console.log('nan is nan:', Number.isNaN(clamp(NaN, 1, 10)));
try {
  clamp(1, 10, 1);
} catch (err) {
  console.log('reversed name:', err.name);
  console.log('reversed message:', err.message);
}
