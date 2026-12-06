import { memoize } from '../project/src/index.js';
let calls = 0;
const square = memoize((n) => {
  calls += 1;
  return n * n;
});
console.log('memo first:', square(4));
console.log('memo second:', square(4));
console.log('calls after two calls:', calls);
console.log('memo other arg:', square(5));
console.log('calls after three calls:', calls);
console.log('cache size:', square.cache.size);
console.log('cache keys:', [...square.cache.keys()].join(','));
const pair = memoize((a, b) => a + b, (a, b) => a + ':' + b);
console.log('pair one:', pair(1, 2));
console.log('pair two:', pair(1, 3));
console.log('pair cache size:', pair.cache.size);
let firstCalls = 0;
const byFirst = memoize((a, b) => {
  firstCalls += 1;
  return a + b;
});
console.log('first only one:', byFirst(1, 2));
console.log('first only two:', byFirst(1, 9));
console.log('first only cache size:', byFirst.cache.size);
console.log('first only calls:', firstCalls);
const countKeys = memoize((obj) => Object.keys(obj).length);
console.log('object one:', countKeys({ a: 1 }));
console.log('object two:', countKeys({ a: 1 }));
console.log('object cache size:', countKeys.cache.size);
let jsonCalls = 0;
const byJson = memoize((obj) => {
  jsonCalls += 1;
  return Object.keys(obj).length;
}, (obj) => JSON.stringify(obj));
console.log('json key first:', byJson({ a: 1 }));
console.log('json key second:', byJson({ a: 1 }));
console.log('json key calls:', jsonCalls);
console.log('json key cache size:', byJson.cache.size);
