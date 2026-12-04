'use strict';
// بناء سلسلة يدويًا: كل مستوى أب للمستوى اللي تحته
const level0 = { level: 0 };
const level1 = Object.create(level0);
const level2 = Object.create(level1);
const level3 = Object.create(level2);
level3.own = true;
function depthOf(obj, key) {
  let hops = 0;
  let current = obj;
  while (current) {
    if (Object.hasOwn(current, key)) return hops;
    current = Object.getPrototypeOf(current);
    hops++;
  }
  return -1;
}
console.log(depthOf(level3, 'own'));
console.log(depthOf(level3, 'level'));
console.log(depthOf(level3, 'missing'));
console.log(Object.getPrototypeOf(level0) === Object.prototype);
