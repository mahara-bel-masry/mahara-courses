'use strict';
// خاصية موروثة writable false بتمنع الكتابة على الابن كمان
const base = {};
Object.defineProperty(base, 'v', { value: 1, writable: false });
const kid = Object.create(base);
try { kid.v = 2; } catch (e) { console.log(e.constructor.name); }
console.log(kid.v, Object.hasOwn(kid, 'v'));
Object.defineProperty(kid, 'v', { value: 2, enumerable: true });
console.log(kid.v, Object.hasOwn(kid, 'v'), base.v);
