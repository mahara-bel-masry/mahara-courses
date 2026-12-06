import { chunk } from '../project/src/index.js';
const numbers = [1, 2, 3, 4, 5, 6, 7];
const parts = chunk(numbers, 3);
console.log('chunk count:', parts.length);
console.log('first chunk:', parts[0].join(','));
console.log('last chunk:', parts[2].join(','));
console.log('last length:', parts[2].length);
console.log('exact split:', chunk([1, 2, 3, 4], 2).map((p) => p.join('-')).join('|'));
console.log('bigger than list:', chunk([1, 2], 10).length);
console.log('bigger first length:', chunk([1, 2], 10)[0].length);
console.log('empty:', chunk([], 3).length);
try {
  chunk([1, 2, 3], 0);
} catch (err) {
  console.log('zero name:', err.name);
  console.log('zero message:', err.message);
}
