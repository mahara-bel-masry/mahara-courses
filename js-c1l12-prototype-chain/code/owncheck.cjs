'use strict';
// مين بيسأل عن إيه: keys وfor..in وhasOwn
const parent = { a: 1 };
const child = Object.create(parent);
child.b = 2;
console.log(Object.keys(child));
console.log(Object.getOwnPropertyNames(child));
const seen = [];
for (const key in child) seen.push(key);
console.log(seen.join(','));
console.log('a' in child, Object.hasOwn(child, 'a'), child.hasOwnProperty('a'));
