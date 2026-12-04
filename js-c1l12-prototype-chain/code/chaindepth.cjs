'use strict';
// عمق البحث: كل مستوى بيتفحص قبل اللي بعده
function hops(obj, key) {
  let count = 0;
  let current = obj;
  while (current) {
    if (Object.hasOwn(current, key)) return count;
    current = Object.getPrototypeOf(current);
    count++;
  }
  return -1;
}
const shallow = { own: 1 };
console.log('own', hops(shallow, 'own'));
console.log('toString', hops(shallow, 'toString'));
const deep = Object.create(Object.create(Object.create({ far: 1 })));
console.log('far', hops(deep, 'far'));
console.log('missing', hops(deep, 'missing'));
const arr = [1, 2, 3];
console.log('push', hops(arr, 'push'));
console.log('keys-own', Object.keys(arr).length);
const forin = [];
for (const key in arr) forin.push(key);
console.log('forin', forin.join(','));
