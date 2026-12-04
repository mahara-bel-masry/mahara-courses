'use strict';
// prototype على الدالة، و__proto__ على الكائن
function Item() {}
const item = new Item();
console.log(typeof Item.prototype);
console.log(Object.hasOwn(Item, 'prototype'));
console.log(Object.hasOwn(item, 'prototype'));
console.log(Object.getPrototypeOf(item) === Item.prototype);
console.log(Object.getPrototypeOf(Item) === Function.prototype);
console.log(Object.getPrototypeOf(Item.prototype) === Object.prototype);
console.log(item.__proto__ === Item.prototype);
