'use strict';
// length في الـarray خاصية writable بس مش enumerable ولا configurable
const arr = [1, 2, 3];
console.log(Object.getOwnPropertyDescriptor(arr, 'length'));
arr.length = 1;
console.log(arr);
Object.defineProperty(arr, 'length', { writable: false });
try { arr.push(9); } catch (e) { console.log(e.constructor.name); }
console.log(arr, Object.keys(arr));
