'use strict';
// سلاسل جاهزة: المصفوفة والنص
const list = [1, 2, 3];
console.log(Object.getPrototypeOf(list) === Array.prototype);
console.log(Object.getPrototypeOf(Array.prototype) === Object.prototype);
console.log(Object.getPrototypeOf(Object.prototype));
console.log(list instanceof Array, list instanceof Object);
console.log(Array.isArray(list), Array.isArray({}));
const text = 'نص';
console.log(Object.getPrototypeOf(text) === String.prototype);
console.log('abc'.toUpperCase().length);
console.log('نص'.constructor === String);
