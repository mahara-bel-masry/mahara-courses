'use strict';
// أدوات الكشف: السؤال بدل التخمين
function Base() {}
Base.prototype.kind = 'أساس';
const item = new Base();
item.own = 1;
console.log(Object.getPrototypeOf(item) === Base.prototype);
console.log(Object.hasOwn(item, 'kind'));
console.log(Object.keys(item));
console.log(Object.getOwnPropertyNames(Base.prototype));
console.log(Reflect.ownKeys(item));
console.log(Object.prototype.hasOwnProperty.call(item, 'kind'));
console.log(Object.getPrototypeOf(Object.getPrototypeOf(item)) === Object.prototype);
