import { pipe } from '../project/src/index.js';
const run = pipe((n) => n + 1, (n) => n * 2, (n) => 'value ' + n);
console.log('pipe result:', run(3));
const single = pipe((n) => n + 10);
console.log('single function:', single(5));
const withLimit = pipe((n) => n * 3, (n) => Math.min(n, 20));
console.log('pipe with limit:', withLimit(9));
try {
  pipe();
} catch (err) {
  console.log('empty pipe name:', err.name);
  console.log('empty pipe message:', err.message);
}
const order = pipe((text) => text.trim(), (text) => text.toUpperCase(), (text) => text.length);
console.log('order result:', order('  abc  '));
