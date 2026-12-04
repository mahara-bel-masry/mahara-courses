'use strict';
// كل خاصية ليها وصف: value وwritable وenumerable وconfigurable
const o = { name: 'Ali', age: 30 };
console.log(Object.getOwnPropertyDescriptor(o, 'name'));
console.log(Object.getOwnPropertyDescriptor(o, 'missing'));
const all = Object.getOwnPropertyDescriptors(o);
console.log(Object.keys(all));
console.log(all.age.writable, all.age.enumerable, all.age.configurable);
