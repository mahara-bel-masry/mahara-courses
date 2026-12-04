'use strict';
// كل كائن ليه أب: prototype
const user = { name: 'سلمى' };
console.log(Object.getPrototypeOf(user) === Object.prototype);
console.log(typeof user.toString);
console.log(user.hasOwnProperty('name'));
const empty = {};
console.log(Object.getPrototypeOf(empty) === Object.prototype);
